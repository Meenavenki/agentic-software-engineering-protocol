# M7 Concrete Pipeline Inventory

## Consumer Test Layout

| Purpose | Repository location |
|---|---|
| Schema Layer product suites | `tests/schema/object/`, `tests/schema/property/` |
| Entity-owned tests | `tests/object/`, `tests/property/` |
| Reusable test-framework consumer infrastructure | `tests/framework/object/`, `tests/framework/property/` |
| Reusable Schema Layer definition and adapters | `tests/framework/layer/schema/` |
| Curated Manual-provider value sets | `tests/framework/manual_values/object/`, `tests/framework/manual_values/property/` |

`tests/framework/` now contains only the entity-specific infrastructure required
by the approved Object/Property pipeline. Manual curated data remains in the
separate `tests/framework/manual_values/` branch and is loaded by the entity
infrastructure into `ValueSetRepository`. A cross-entity folder will be
introduced only when a concrete shared Orthogonal Set requires it; its name
uses the involved entity names sorted alphabetically and joined with `-` (for
example, `object-property/`).

## Pipeline Source Map

| Layer | Source location | Existing evidence |
|---|---|---|
| Schema validation | `schemas/` | Object and Property schemas plus shared schema definitions are present. |
| APPIR generation and validation | `app_model/` | The repository uses `app_model/`; no `app-mode1/` directory exists. |
| DBIR generation and validation | `generators/db_generator/ir/` | Database, Object, Property, and related DBIR models/builders/loaders are present. |
| DBIR diff generation and validation | `generators/db_generator/diff/` | Object, Property, and related diff implementations are present. |
| PostgreSQL provider | `generators/db_generator/providers/postgres/v16/` | PostgreSQL v16 provider, validator, metadata, emitters, and renderers are present. |

PostgreSQL v16 is the only provider included in this Initiative. MySQL, MSSQL,
SQLite, and other providers will be addressed by separate future initiatives;
their implementation state is not part of M7 inventory reconciliation or
acceptance.

## Existing Test Evidence

- Current repository tests already cover DBIR, DBIR diff, and PostgreSQL provider units under `tests/generators/db_generator/`.
- M7 adds framework-consumer orchestration and feature tests; it does not replace these existing unit suites.

## Schema-Layer Observation

The curated `string-default-exceeds-max-length` representative is Schema-valid,
because `schemas/property/property-schema.json` does not constrain a property's
`default` value against `typeAttributes.maxLength`. Repository investigation
also confirmed that `app_model.AppIRValidator` currently accepts the resulting
`PropertyAppIR` without an issue. This is an APPIR-Layer defect tracked in
WI-0013: the APPIR validator must validate every explicit default against its
property type and applicable type attributes, and the APPIR consumer Test must
retain resulting issues and prevent propagation. The maximum-length mismatch is
one regression case within that general validation. The Schema Layer therefore
admits it as a valid target; WI-0013 owns its expected APPIR semantic rejection.

## Object Single-Valued Provider Bindings

| Attribute | Source schema | Provider |
|---|---|---|
| `id` | `schemas/common/entity-id-schema.json` | SchemaValueProvider with the registered Pattern Provider. |
| `name` | `schemas/common/name-schema.json` | SchemaValueProvider with the registered Pattern Provider. |
| `version` | `schemas/common/version-schema.json` | SchemaValueProvider with the registered Pattern Provider. |
| `description` | `schemas/common/text-512-schema.json` | SchemaValueProvider with the registered Pattern Provider. |
| `category` | `schemas/common/text-50-schema.json` | SchemaValueProvider with the registered Pattern Provider. |
| `isPersistent` | `schemas/object/object-meta-schema.json#/properties/object/properties/isPersistent` | SchemaValueProvider with Boolean generation. |

The Pattern Provider supplies representative values for registered predefined patterns. No manual value set is required for the Object scalar attributes at this stage.

## Property Single-Valued Provider Bindings

| Attribute | Provider |
|---|---|
| `id`, `name`, `description` | SchemaValueProvider with the registered Pattern Provider. |
| `isPersistent`, `isEncrypted`, `isSystem`, `isComputed`, `autoGenerate`, `allowFilter` | SchemaValueProvider with Boolean generation. |
| `type`, `typeAttributes`, `default`, `isNullable` | One coupled ManualValueProvider Dimension. |

`default` is coupled because its valid values depend on `type`,
`typeAttributes`, and nullability. The coupled Manual value set includes
explicit no-default, valid-default, invalid-default, explicit-null nullable,
and explicit-null non-nullable representatives. Missing `isNullable` keys
exercise the schema default of `true`; both finite Boolean values and one
incompatible type are also represented explicitly.

For `type: enum`, allowed attributes are `storageFormat`, `values`, `migration`, and `maxLength` only for string storage. The curated negative matrix must reject string-family `minLength` and `pattern`, along with non-enum range, precision, scale, timezone, and temporal attributes.

Manual value-set IDs use the owning entity followed by participating member paths, all kebab-cased and sorted alphabetically. The initial coupled Property value set is `property-default-type-type-attributes`.

DBIR auto-generation is intentionally a separate semantic suite rather than an
extension of the scalar `autoGenerate` member. Its valid state depends on a
coupled configuration (`autoGenerate`, type, type attributes, nullability,
computed/default/persistence state) and Object-level primary-key topology. The
configuration set uses representative values for the three finite supported
types and each distinct rejection family; the topology set retains complete
`uniqueSets` lists for sole and composite primary keys. Only valid sole-key
integer, GUID, and ULID cases qualify for bootstrap DBIR-diff execution.
`autoGenerate=true` on a nonpersistent property is rejected in APPIR because
nonpersistent properties do not cross the APPIR-to-DBIR projection boundary;
the remaining database-specific auto-generation rules are asserted in DBIR.

## Next M7 Work

WI-0013 binds `AppIRBuilder.build(CompleteApplicationInput.to_file_mapping())`
and `AppIRValidator.validate(AppModelIR)` to the concrete APPIR Layer. WI-0014
now consumes that admitted APPIR Observable through the production DBIR builder
and validator, then consumes the admitted DBIR Observable through production
diff generation and both ChangeSet validators. Each Layer retains its
canonical/native artifact and registered diagnostics and only exposes validated
targets downstream.

The concrete APPIR proof consists of independent Object, Property, and duplicate
Object-ID pytest suites. The Property suite includes a general explicit-default
compatibility matrix; the duplicate suite confirms all source Object occurrences
survive building until validation. DBIR and DBIR diff use separate Object and
Property pytest suite classes under `tests/db_model/`; WI-0014 is submitted for
Founder review through RD-046. WI-0015 is the next sequential M7 batch after
acceptance.
