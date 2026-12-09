<?php
/**
 * Setup script to create 20+ WooCommerce products for Graana real estate website
 * Run with: docker exec graana-clone-wordpress-1 php /tmp/setup-products.php
 */

require 'wp-blog-header.php';

// Set up product data - Graana real estate themed
$products = [
    [
        'name' => 'House for Sale in DHA Lahore',
        'price' => '45000000',
        'category' => 'Houses',
        'bedrooms' => 5,
        'bathrooms' => 3,
        'area' => '10 marla',
        'location' => 'DHA Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Luxury Apartment in Islamabad',
        'price' => '85000000',
        'category' => 'Apartments',
        'bedrooms' => 3,
        'bathrooms' => 2,
        'area' => '2000 sq ft',
        'location' => 'Islamabad',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Residential Plot in Bahria Town',
        'price' => '12000000',
        'category' => 'Residential Plots',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '1 kanal',
        'location' => 'Bahria Town',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Commercial Property in Gulberg',
        'price' => '250000000',
        'category' => 'Commercial Properties',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '5000 sq ft',
        'location' => 'Gulberg',
        'type' => 'For Sale',
    ],
    [
        'name' => 'House for Rent in Lahore',
        'price' => '150000',
        'category' => 'Houses',
        'bedrooms' => 3,
        'bathrooms' => 2,
        'area' => '10 marla',
        'location' => 'Lahore',
        'type' => 'For Rent',
    ],
    [
        'name' => 'Apartment for Rent in Islamabad',
        'price' => '80000',
        'category' => 'Apartments',
        'bedrooms' => 2,
        'bathrooms' => 1,
        'area' => '1200 sq ft',
        'location' => 'Islamabad',
        'type' => 'For Rent',
    ],
    [
        'name' => 'Plot for Rent in Bahria Town',
        'price' => '50000',
        'category' => 'Residential Plots',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '2 kanal',
        'location' => 'Bahria Town',
        'type' => 'For Rent',
    ],
    [
        'name' => 'Office Space in DHA Karachi',
        'price' => '3500000',
        'category' => 'Commercial Properties',
        'bedrooms' => 0,
        'bathrooms' => 2,
        'area' => '2500 sq ft',
        'location' => 'DHA Karachi',
        'type' => 'For Rent',
    ],
    [
        'name' => 'Villa in DHA Islamabad',
        'price' => '120000000',
        'category' => 'Houses',
        'bedrooms' => 6,
        'bathrooms' => 4,
        'area' => '1 kanal',
        'location' => 'DHA Islamabad',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Mall in Gulberg',
        'price' => '850000000',
        'category' => 'Commercial Properties',
        'bedrooms' => 0,
        'bathrooms' => 5,
        'area' => '10000 sq ft',
        'location' => 'Gulberg',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore House 1',
        'price' => '50000000',
        'category' => 'Houses',
        'bedrooms' => 4,
        'bathrooms' => 3,
        'area' => '10 marla',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore House 2',
        'price' => '52000000',
        'category' => 'Houses',
        'bedrooms' => 3,
        'bathrooms' => 2,
        'area' => '10 marla',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore House 3',
        'price' => '48000000',
        'category' => 'Houses',
        'bedrooms' => 5,
        'bathrooms' => 3,
        'area' => '10 marla',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Apartment 1',
        'price' => '35000000',
        'category' => 'Apartments',
        'bedrooms' => 2,
        'bathrooms' => 2,
        'area' => '1500 sq ft',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Apartment 2',
        'price' => '37000000',
        'category' => 'Apartments',
        'bedrooms' => 3,
        'bathrooms' => 2,
        'area' => '1800 sq ft',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Apartment 3',
        'price' => '33000000',
        'category' => 'Apartments',
        'bedrooms' => 2,
        'bathrooms' => 1,
        'area' => '1200 sq ft',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Test StudentID-1',
        'price' => '1000000',
        'category' => 'Houses',
        'bedrooms' => 2,
        'bathrooms' => 2,
        'area' => '10 marla',
        'location' => 'Lahore',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Test StudentID-2',
        'price' => '1100000',
        'category' => 'Apartments',
        'bedrooms' => 3,
        'bathrooms' => 2,
        'area' => '1500 sq ft',
        'location' => 'Islamabad',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Plot 1',
        'price' => '15000000',
        'category' => 'Residential Plots',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '2 kanal',
        'location' => 'Bahria Town',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Plot 2',
        'price' => '16000000',
        'category' => 'Residential Plots',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '2 kanal',
        'location' => 'Bahria Town',
        'type' => 'For Sale',
    ],
    [
        'name' => 'Lahore Plot 3',
        'price' => '14000000',
        'category' => 'Residential Plots',
        'bedrooms' => 0,
        'bathrooms' => 0,
        'area' => '1 kanal',
        'location' => 'Bahria Town',
        'type' => 'For Sale',
    ],
];

foreach ($products as $p) {
    // Create post
    $post_id = wp_insert_post([
        'post_title' => $p['name'],
        'post_status' => 'publish',
        'post_type' => 'product',
    ]);

    if (!is_wp_error($post_id)) {
        // Update post meta
        update_post_meta($post_id, '_price', $p['price']);
        update_post_meta($post_id, '_regular_price', $p['price']);
        update_post_meta($post_id, '_sku', str_replace([' ', '-', ','], '', $p['name']));
        update_post_meta($post_id, '_product_attributes', []);
        update_post_meta($post_id, '_virtual', 'no');
        update_post_meta($post_id, '_downloadable', 'no');

        // Set product data via WC
        WC()->product->set_data_store()->create($post_id);

        // Set name
        wc_update_product_sku($post_id, str_replace([' ', '-', ','], '', $p['name']));

        // Add to category
        $cat_id = get_term_by('name', $p['category'], 'product_cat');
        if ($cat_id) {
            wp_set_object_terms($post_id, $cat_id->term_id, 'product_cat');
        }

        // Set attributes
        if ($p['bedrooms'] > 0) {
            update_post_meta($post_id, '_bedrooms', $p['bedrooms']);
        }
        if ($p['bathrooms'] > 0) {
            update_post_meta($post_id, '_bathrooms', $p['bathrooms']);
        }
        if (!empty($p['area'])) {
            update_post_meta($post_id, '_area', $p['area']);
        }
        update_post_meta($post_id, '_location', $p['location']);
        update_post_meta($post_id, '_product_type', $p['type']);

        echo "Created: {$p['name']}\n";
    }
}

echo "\nAll products created!\n";