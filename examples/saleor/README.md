# Saleor: domain code that imports the GraphQL layer

`layers.json` here is for [saleor/saleor](https://github.com/saleor/saleor) at commit
`d2f08adcb5a3ab90d29ca2b7a4ea35bcadcc2947` (2,628 Python modules of the `saleor` package, tests and fixtures excluded). Saleor is BSD-3-Clause
licensed; nothing of its source is copied here, only module names and the import graph between them.

![Rings view for Saleor: saleor.graphql on top, the domain packages below, the 73 imports up into graphql in lime](rings-dark.png)

## The rule

Saleor states it in the [`AGENTS.md`](https://github.com/saleor/saleor/blob/d2f08adcb5a3ab90d29ca2b7a4ea35bcadcc2947/AGENTS.md#L273) at the root of its repo, under "Code structure and layering":
*"**Non-GraphQL code must never import from the `graphql` layer.** If a domain-layer task or model needs a helper, move that helper into the domain
module and import it *from* the GraphQL layer — never the reverse."*

The layers here are that sentence: `saleor.graphql` is one layer and may import everything else; everything else is the other layer and may not
import `saleor.graphql`. I found no CI check for it in the repo (no import-linter config, no banned-import rule), so it is a written rule.

## What it finds

2,657 imports cross between the two layers; **73 go from domain code into `saleor.graphql`**, from 54 modules. These are imports that cross the
rule as written, for Saleor's maintainers to judge; they are not bugs, and no blame is meant.

- By source: `saleor.plugins` (11), `saleor.webhook` (10), `saleor.core` (9), `saleor.checkout` (7), `saleor.payment` (5), then `app`, `account`,
  `page`, `discount` and others.
- By target: `saleor.graphql.core.utils` (16), `saleor.graphql.core` (6), `saleor.graphql.core.context` (6), `saleor.graphql.plugins.dataloaders` (4),
  `saleor.graphql.webhook.subscription_payload` (3). Helpers in `graphql.core.utils` used by domain code are the case the rule's second sentence describes.
- Four come from the wiring: `saleor.urls` imports the GraphQL view and API, and `saleor.settings` imports two GraphQL modules. The rule as written
  covers them; whether the composition root counts as "non-GraphQL code" is the maintainers' call.

## Reproduce

Rebuild the page without a checkout: `python3 -m code_strata build . --config examples/saleor/layers.json --modules examples/saleor/modules.json`.
To rescan, check out the commit above and run `python3 -m code_strata scan <checkout> --config examples/saleor/layers.json --out modules.json`.

## What the scan misses

- Imports under `if TYPE_CHECKING:` are skipped; imports inside functions count.
- Imports by string (Django `INSTALLED_APPS`, plugin paths in settings, `import_string`) are not seen.
- Tests, `conftest.py` and fixtures are excluded, so test helpers that import `graphql` are not counted.

## The 73 imports

### domain imports graphql (73)

- `saleor.account.i18n_valid_address_extension` -> `saleor.graphql.account.enums`
- `saleor.account.notifications` -> `saleor.graphql.core.utils`
- `saleor.account.tasks` -> `saleor.graphql.plugins.dataloaders`
- `saleor.account.tasks` -> `saleor.graphql.site.dataloaders`
- `saleor.app.management.commands.utils` -> `saleor.graphql.core.utils`
- `saleor.app.manifest_validations` -> `saleor.graphql.core.utils`
- `saleor.app.manifest_validations` -> `saleor.graphql.error`
- `saleor.app.manifest_validations` -> `saleor.graphql.webhook.subscription_query`
- `saleor.checkout.complete_checkout` -> `saleor.graphql.checkout.utils`
- `saleor.checkout.problems` -> `saleor.graphql.core.context`
- `saleor.checkout.search.loaders` -> `saleor.graphql.account.dataloaders`
- `saleor.checkout.search.loaders` -> `saleor.graphql.checkout.dataloaders.models`
- `saleor.checkout.search.loaders` -> `saleor.graphql.core.context`
- `saleor.checkout.search.loaders` -> `saleor.graphql.payment.dataloaders`
- `saleor.checkout.search.loaders` -> `saleor.graphql.product.dataloaders.products`
- `saleor.core.auth_backend` -> `saleor.graphql.account.dataloaders`
- `saleor.core.auth_backend` -> `saleor.graphql.plugins.dataloaders`
- `saleor.core.auth_backend` -> `saleor.graphql.site.dataloaders`
- `saleor.core.db.connection` -> `saleor.graphql.core.context`
- `saleor.core.management.commands.remove_invalid_files` -> `saleor.graphql.core.validators.file`
- `saleor.core.notification.validation` -> `saleor.graphql.channel.utils`
- `saleor.core.notification.validation` -> `saleor.graphql.core.enums`
- `saleor.core.notification.validation` -> `saleor.graphql.utils`
- `saleor.core.utils.metadata_manager` -> `saleor.graphql.meta.inputs`
- `saleor.csv.notifications` -> `saleor.graphql.core.utils`
- `saleor.csv.utils.export` -> `saleor.graphql.product.filters.product`
- `saleor.discount.tasks` -> `saleor.graphql.discount.utils`
- `saleor.discount.utils.promotion` -> `saleor.graphql.discount.utils`
- `saleor.discount.utils.shared` -> `saleor.graphql.core.utils`
- `saleor.giftcard.gateway` -> `saleor.graphql.payment.mutations.transaction.utils`
- `saleor.giftcard.notifications` -> `saleor.graphql.core.utils`
- `saleor.invoice.notifications` -> `saleor.graphql.core.utils`
- `saleor.order.fetch` -> `saleor.graphql.core.types`
- `saleor.order.notifications` -> `saleor.graphql.core.utils`
- `saleor.page.search` -> `saleor.graphql.attribute.dataloaders.assigned_attributes`
- `saleor.page.search` -> `saleor.graphql.core.context`
- `saleor.page.search` -> `saleor.graphql.page.dataloaders`
- `saleor.payment.dataloaders` -> `saleor.graphql.core.dataloaders`
- `saleor.payment.gateways.stripe.plugin` -> `saleor.graphql.core.enums`
- `saleor.payment.gateways.stripe.plugin` -> `saleor.graphql.core`
- `saleor.payment.gateways.stripe.webhooks` -> `saleor.graphql.core`
- `saleor.payment.utils` -> `saleor.graphql.core.utils`
- `saleor.permission.utils` -> `saleor.graphql.utils`
- `saleor.plugins.admin_email.plugin` -> `saleor.graphql.plugins.dataloaders`
- `saleor.plugins.admin_email.tasks` -> `saleor.graphql.core.utils`
- `saleor.plugins.base_plugin` -> `saleor.graphql.core`
- `saleor.plugins.manager` -> `saleor.graphql.core`
- `saleor.plugins.openid_connect.plugin` -> `saleor.graphql.core`
- `saleor.plugins.openid_connect.utils` -> `saleor.graphql.account.mutations.authentication.utils`
- `saleor.plugins.user_email.plugin` -> `saleor.graphql.plugins.dataloaders`
- `saleor.plugins.user_email.tasks` -> `saleor.graphql.core.utils`
- `saleor.plugins.views` -> `saleor.graphql.core`
- `saleor.plugins.webhook.plugin` -> `saleor.graphql.core.context`
- `saleor.plugins.webhook.plugin` -> `saleor.graphql.webhook.subscription_payload`
- `saleor.product.utils.variants` -> `saleor.graphql.discount.utils`
- `saleor.settings` -> `saleor.graphql.graphql_core`
- `saleor.settings` -> `saleor.graphql.promise`
- `saleor.shipping.interface` -> `saleor.graphql.core.utils`
- `saleor.site.apps` -> `saleor.graphql.shop.types`
- `saleor.site.patch_sites` -> `saleor.graphql.core.context`
- `saleor.thumbnail.views` -> `saleor.graphql.core.utils`
- `saleor.urls` -> `saleor.graphql.api`
- `saleor.urls` -> `saleor.graphql.views`
- `saleor.webhook.circuit_breaker.breaker_board` -> `saleor.graphql.app.enums`
- `saleor.webhook.circuit_breaker.storage` -> `saleor.graphql.app.enums`
- `saleor.webhook.observability.obfuscation` -> `saleor.graphql.api`
- `saleor.webhook.response_schemas.payment` -> `saleor.graphql.core.utils`
- `saleor.webhook.response_schemas.shipping` -> `saleor.graphql.core.utils`
- `saleor.webhook.response_schemas.transaction` -> `saleor.graphql.core.utils`
- `saleor.webhook.transport.asynchronous.transport` -> `saleor.graphql.webhook.subscription_payload`
- `saleor.webhook.transport.asynchronous.transport` -> `saleor.graphql.webhook.subscription_types`
- `saleor.webhook.transport.synchronous.transport` -> `saleor.graphql.webhook.subscription_payload`
- `saleor.webhook.transport.synchronous.transport` -> `saleor.graphql.webhook.subscription_types`
