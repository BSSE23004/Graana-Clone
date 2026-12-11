<?php
/**
 * Idempotently configure Graana's WooCommerce catalog for the local assignment.
 * Run inside the WordPress container after activating the Graana Local theme.
 */

require_once '/var/www/html/wp-load.php';

if (!function_exists('wc_get_product')) {
    fwrite(STDERR, "WooCommerce must be active before catalog setup.\n");
    exit(1);
}

$categories = [
    'Houses' => 'houses',
    'Apartments' => 'apartments',
    'Residential Plots' => 'residential-plots',
    'Commercial Properties' => 'commercial-properties',
];

foreach ($categories as $name => $slug) {
    if (!term_exists($slug, 'product_cat')) {
        wp_insert_term($name, 'product_cat', ['slug' => $slug]);
    }
}

$properties = [
    ['House for Sale in DHA Lahore', 45000000, 'Houses', 5, 3, '10 Marla', 'DHA Phase 6, Lahore', 'For Sale', 'property-house-1.jpg'],
    ['Luxury Apartment in Islamabad', 85000000, 'Apartments', 3, 2, '2,000 Sq Ft', 'F-10, Islamabad', 'For Sale', 'property-apartment-1.jpg'],
    ['Residential Plot in Bahria Town Lahore', 12000000, 'Residential Plots', 0, 0, '1 Kanal', 'Bahria Town, Lahore', 'For Sale', 'property-plot.jpg'],
    ['Commercial Property in Gulberg Lahore', 250000000, 'Commercial Properties', 0, 0, '5,000 Sq Ft', 'Gulberg III, Lahore', 'For Sale', 'property-commercial.jpg'],
    ['House for Rent in Lahore', 150000, 'Houses', 3, 2, '10 Marla', 'Johar Town, Lahore', 'For Rent', 'property-house-2.jpg'],
    ['Apartment for Rent in Islamabad', 80000, 'Apartments', 2, 1, '1,200 Sq Ft', 'G-11, Islamabad', 'For Rent', 'property-apartment-2.jpg'],
    ['Plot for Rent in Bahria Town Lahore', 50000, 'Residential Plots', 0, 0, '2 Kanal', 'Bahria Town, Lahore', 'For Rent', 'property-plot.jpg'],
    ['Office Space in DHA Karachi', 3500000, 'Commercial Properties', 0, 2, '2,500 Sq Ft', 'DHA Phase 5, Karachi', 'For Rent', 'property-commercial.jpg'],
    ['Villa in DHA Islamabad', 120000000, 'Houses', 6, 4, '1 Kanal', 'DHA Phase 2, Islamabad', 'For Sale', 'property-house-1.jpg'],
    ['Mall in Gulberg Lahore', 850000000, 'Commercial Properties', 0, 5, '10,000 Sq Ft', 'Gulberg, Lahore', 'For Sale', 'property-commercial.jpg'],
    ['5 Marla House in Johar Town Lahore', 28500000, 'Houses', 4, 3, '5 Marla', 'Johar Town, Lahore', 'For Sale', 'property-house-2.jpg'],
    ['10 Marla House in Bahria Town Lahore', 39000000, 'Houses', 5, 4, '10 Marla', 'Bahria Town, Lahore', 'For Sale', 'property-house-1.jpg'],
    ['1 Kanal House in DHA Lahore', 98000000, 'Houses', 6, 5, '1 Kanal', 'DHA Phase 8, Lahore', 'For Sale', 'property-house-2.jpg'],
    ['Family Apartment in Gulberg Lahore', 32000000, 'Apartments', 3, 2, '1,650 Sq Ft', 'Gulberg, Lahore', 'For Sale', 'property-apartment-1.jpg'],
    ['Penthouse Apartment in Islamabad', 69000000, 'Apartments', 4, 4, '2,800 Sq Ft', 'E-11, Islamabad', 'For Sale', 'property-apartment-2.jpg'],
    ['Studio Apartment in Bahria Town Islamabad', 95000, 'Apartments', 1, 1, '650 Sq Ft', 'Bahria Town, Islamabad', 'For Rent', 'property-apartment-1.jpg'],
    ['5 Marla Residential Plot in Lahore', 9000000, 'Residential Plots', 0, 0, '5 Marla', 'Lake City, Lahore', 'For Sale', 'property-plot.jpg'],
    ['10 Marla Corner Plot in Islamabad', 16000000, 'Residential Plots', 0, 0, '10 Marla', 'B-17, Islamabad', 'For Sale', 'property-plot.jpg'],
    ['Commercial Plaza in Blue Area Islamabad', 420000000, 'Commercial Properties', 0, 0, '7,500 Sq Ft', 'Blue Area, Islamabad', 'For Sale', 'property-commercial.jpg'],
    ['Retail Office in Gulberg Lahore', 180000, 'Commercial Properties', 0, 1, '1,100 Sq Ft', 'Gulberg, Lahore', 'For Rent', 'property-commercial.jpg'],
    ['Test BSSE23004', 1000000, 'Houses', 2, 2, '10 Marla', 'Lahore', 'For Sale', 'property-house-1.jpg'],
    ['Test BSSE23027', 1100000, 'Apartments', 3, 2, '1,500 Sq Ft', 'Islamabad', 'For Sale', 'property-apartment-2.jpg'],
    ['Corner House in Bahria Enclave Islamabad', 57000000, 'Houses', 4, 4, '8 Marla', 'Bahria Enclave, Islamabad', 'For Sale', 'property-house-2.jpg'],
    ['Furnished Apartment in Karachi', 135000, 'Apartments', 2, 2, '1,300 Sq Ft', 'Clifton, Karachi', 'For Rent', 'property-apartment-1.jpg'],
    ['8 Marla House in Lake City Lahore', 36000000, 'Houses', 4, 3, '8 Marla', 'Lake City, Lahore', 'For Sale', 'property-house-1.jpg'],
    ['Apartment for Rent in Johar Town Lahore', 95000, 'Apartments', 2, 2, '1,200 Sq Ft', 'Johar Town, Lahore', 'For Rent', 'property-apartment-2.jpg'],
    ['Office Floor in Blue Area Islamabad', 450000, 'Commercial Properties', 0, 2, '3,000 Sq Ft', 'Blue Area, Islamabad', 'For Rent', 'property-commercial.jpg'],
    ['Commercial Shop in DHA Lahore', 28000000, 'Commercial Properties', 0, 0, '900 Sq Ft', 'DHA Phase 5, Lahore', 'For Sale', 'property-commercial.jpg'],
    ['Residential Plot in Bahria Town Karachi', 14000000, 'Residential Plots', 0, 0, '500 Sq Yd', 'Bahria Town, Karachi', 'For Sale', 'property-plot.jpg'],
    ['Farmhouse near Islamabad', 165000000, 'Houses', 5, 4, '2 Kanal', 'Margalla View, Islamabad', 'For Sale', 'property-house-2.jpg'],
];

$updated = 0;
foreach ($properties as $index => [$name, $price, $category, $bedrooms, $bathrooms, $area, $location, $deal_type, $image]) {
    $sku = sprintf('GRAANA-%03d', $index + 1);
    $product_id = wc_get_product_id_by_sku($sku);

    // The existing assignment database has one product in each ID from 10 to 39.
    // On a fresh WordPress install, create products by SKU instead.
    if (!$product_id) {
        $legacy_id = 10 + $index;
        $legacy_post = get_post($legacy_id);
        $product_id = $legacy_post && $legacy_post->post_type === 'product' ? $legacy_id : 0;
    }

    $product = $product_id ? wc_get_product($product_id) : new WC_Product_Simple();
    if (!$product) {
        $product = new WC_Product_Simple();
    }

    $product->set_name($name);
    $product->set_status('publish');
    $product->set_sku($sku);
    $product->set_regular_price((string) $price);
    $product->set_price((string) $price);
    $product->set_virtual(true);
    $product->set_downloadable(false);
    $product->set_manage_stock(false);
    $product->set_stock_status('instock');
    $product->set_catalog_visibility('visible');
    $product->set_description(sprintf(
        '%s in %s. This local demonstration listing is included for the Graana Assignment 3 property catalog. Contact the property team for listing details.',
        esc_html($deal_type),
        esc_html($location)
    ));
    $product->set_short_description(sprintf('%s · %s · %s', esc_html($area), esc_html($location), esc_html($deal_type)));
    $product_id = $product->save();

    $term = get_term_by('slug', $categories[$category], 'product_cat');
    if ($term && !is_wp_error($term)) {
        wp_set_object_terms($product_id, [(int) $term->term_id], 'product_cat', false);
    }

    update_post_meta($product_id, '_bedrooms', (string) $bedrooms);
    update_post_meta($product_id, '_bathrooms', (string) $bathrooms);
    update_post_meta($product_id, '_area', $area);
    update_post_meta($product_id, '_location', $location);
    update_post_meta($product_id, '_deal_type', $deal_type);
    update_post_meta($product_id, '_graana_image', $image);
    wc_delete_product_transients($product_id);
    $updated++;
}

// Free stale slugs from the original database before assigning the final URLs.
foreach ($properties as $index => [$name]) {
    $product_id = wc_get_product_id_by_sku(sprintf('GRAANA-%03d', $index + 1));
    if ($product_id) {
        wp_update_post(['ID' => $product_id, 'post_name' => sprintf('graana-listing-%03d', $index + 1)]);
    }
}
foreach ($properties as $index => [$name]) {
    $product_id = wc_get_product_id_by_sku(sprintf('GRAANA-%03d', $index + 1));
    if ($product_id) {
        wp_update_post(['ID' => $product_id, 'post_name' => sanitize_title($name)]);
    }
}

update_option('blogname', 'Graana.com');
update_option('blogdescription', 'Find a place to belong. Explore properties across Pakistan.');
update_option('blog_public', '1');
update_option('woocommerce_currency', 'PKR');
update_option('woocommerce_currency_pos', 'left');
update_option('woocommerce_price_thousand_sep', ',');
update_option('woocommerce_price_decimal_sep', '.');
update_option('woocommerce_price_num_decimals', '0');
update_option('woocommerce_default_country', 'PK:IS');
update_option('woocommerce_store_city', 'Islamabad');
update_option('woocommerce_coming_soon', 'no');
update_option('permalink_structure', '/%postname%/');
flush_rewrite_rules(false);
switch_theme('graana');

printf("Catalog setup complete: %d properties updated.\n", $updated);
printf("Lahore-named properties: %d. Test properties: Test BSSE23004, Test BSSE23027.\n", count(array_filter($properties, static fn($item) => stripos($item[0], 'Lahore') !== false)));
