# The online store (D2C)

Plans, store charges, app prices and shipping rates change: check live on the official pages and write the date. The owner buys every plan and app.

## 1. Does this business need a store?

A store (cart, catalogue, shipping, stock) is worth it when the business sells physical products to consumers often: many products or variants, repeat orders, orders from outside the city. One product or pre-orders: a Payment Page with address fields is enough. Selling mostly on WhatsApp: a WhatsApp catalogue (A14) plus Payment Links may be enough for now. Say which and why.

## 2. Shopify or WooCommerce

- **Shopify** (Hemant asked for Shopify guidance): hosted, quick to set up, many apps. Costs to show, all checked live: the monthly plan in rupees, Shopify's extra charge on orders paid through a third-party gateway such as Razorpay (about 2% on Basic, 1% on Grow, 0.6% on Advanced when last checked; manual COD orders are not charged), the gateway fee, paid apps and the theme. Work one example: a Rs 500 prepaid order on Basic pays about Rs 10 to Shopify plus about Rs 10 + GST to Razorpay; compare the plans at this business's monthly orders.
- **WooCommerce**: if the business already has WordPress on A15's hosting and A1 runs the site; no store platform fee, but plugins, upkeep and security are the business's job.
Choose with the owner; write the reason and the monthly cost estimate (in `store/plan-PRIVATE.md`).

## 3. Shopify set-up (screen by screen, the owner logged in)

1. Account in the business owner's name (not a relative's or an agency's); the store name and the domain from A15 connected (DNS changes with A15's safe steps).
2. Store details: legal name, address, GSTIN if registered, currency INR, time zone, the email customers see.
3. Taxes: GST set as the CA advises (prices including or excluding tax, HSN codes on products).
4. Payments: Razorpay's Shopify app connected with the owner's Razorpay account (keys entered by the owner in the app's own screen); COD on or off by decision (section 5), as Shopify's manual payment method, or through Razorpay Magic Checkout's COD at its own fee (checked live).
   Shipping zones limited to the home state until a GSTIN exists (`payments-setup.md` section 8).
5. Products: from `products.md` only: title, honest description written by Module 7's rules, real photos (A12 for edits; AI images only as A12's rules allow, never altering the product), variants, price, compare-at price only if it was a real earlier price, weight and size for shipping, stock.
6. Shipping: zones and rates; an aggregator app (for example Shiprocket) for courier choice, labels and tracking, with its plan and per-order and COD charges checked live.
7. Policies (`payments-setup.md` section 7) in the store's policy settings and footer; the contact and grievance details.
8. Theme and pages: the design system pack (A12) for colours and fonts, A1 for structure; fast on a phone.
9. Notifications: order confirmation, shipping, delivery emails; WhatsApp order updates through A14's provider integration if chosen.
10. Test orders (prepaid in test mode, one COD cancelled before pickup), then the owner removes the store password and goes live.

## 4. Payments on the store

Prepaid first (UPI, cards, net banking); show the methods clearly; a prepaid offer only if the business really gives it and it is the same everywhere. Failed payments: a recovery message by email or WhatsApp (A14) once, not repeated.

## 5. COD and returns

- COD brings orders but also returns-to-origin (RTO), which cost shipping both ways. Decide COD per business: on, off, or on with a limit and a small COD charge (said on the page).
- Fragile goods (glass jars, liquids): sealed lids, leak-proof inner bag, bubble wrap and a strong outer box, a drop test before the first dispatch; the aggregator's rules on liquids and breakage claims checked live.
- COD checks: confirm the order and address on WhatsApp (A14 template) before dispatch; skip or call when the address is incomplete.
- Returns: the policy (window, condition, who pays shipping), the aggregator's return pickup, refund by the owner after the item is checked. A defective or wrong item is always replaced or refunded.
- Track `cod_share` and `rto_share` monthly; act when RTO rises.

## 6. Product and packaging rules (check with the CA or lawyer)

- Pre-packaged goods carry the Legal Metrology details (maker or packer, net quantity, MRP, month of manufacture or import, consumer care contact); the product page shows the same key details.
- Food needs FSSAI licence or registration first, and its number, logo, ingredients, veg or non-veg mark, best-before and allergen details on the label as FSSAI requires (checked live); imported goods show the country of origin; cosmetics, supplements, medical devices, ayurvedic products and children's products have their own rules (checked live).
- No claims on product pages beyond what `ai-rules.md` and the proof allow.

## 7. The store's numbers (monthly)

Visits, add-to-cart, checkout started, orders (prepaid and COD), payment failure rate, average order value, repeat buyers, RTO and return rates, top products, refund reasons. Counts and rates in `monthly-log.csv`; money in `monthly-PRIVATE.md`. One fix a month, at the step with the biggest drop.
