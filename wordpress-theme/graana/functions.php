<?php
/**
 * Graana Local theme setup and property helpers.
 *
 * @package Graana_Local
 */

if (!defined('ABSPATH')) {
    exit;
}

function graana_theme_setup(): void
{
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', ['search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script']);
    add_theme_support('woocommerce', [
        'thumbnail_image_width' => 640,
        'single_image_width' => 1200,
        'product_grid' => ['default_rows' => 3, 'min_rows' => 1, 'max_rows' => 8, 'default_columns' => 3, 'min_columns' => 1, 'max_columns' => 4],
    ]);
    register_nav_menus(['primary' => __('Primary navigation', 'graana-local')]);
}
add_action('after_setup_theme', 'graana_theme_setup');

function graana_enqueue_assets(): void
{
    $theme_version = wp_get_theme()->get('Version');
    wp_enqueue_style('graana-local', get_stylesheet_uri(), [], $theme_version);
    wp_enqueue_style('graana-local-main', get_template_directory_uri() . '/assets/css/main.css', ['graana-local'], $theme_version);
}
add_action('wp_enqueue_scripts', 'graana_enqueue_assets');

function graana_product_image_url(int $product_id): string
{
    $featured_image = get_the_post_thumbnail_url($product_id, 'large');
    if ($featured_image) {
        return $featured_image;
    }

    $custom_image = get_post_meta($product_id, '_graana_image', true);
    if (is_string($custom_image) && $custom_image !== '') {
        return get_template_directory_uri() . '/assets/images/' . rawurlencode(basename($custom_image));
    }

    $category_images = [
        'houses' => 'property-house-1.jpg',
        'apartments' => 'property-apartment-1.jpg',
        'residential-plots' => 'property-plot.jpg',
        'commercial-properties' => 'property-commercial.jpg',
    ];
    $terms = get_the_terms($product_id, 'product_cat');
    if (is_array($terms)) {
        foreach ($terms as $term) {
            if (isset($category_images[$term->slug])) {
                return get_template_directory_uri() . '/assets/images/' . $category_images[$term->slug];
            }
        }
    }

    return get_template_directory_uri() . '/assets/images/property-house-2.jpg';
}

function graana_product_meta(int $product_id, string $key, string $fallback = ''): string
{
    $value = get_post_meta($product_id, $key, true);
    return is_scalar($value) && (string) $value !== '' ? (string) $value : $fallback;
}

function graana_product_card(int $product_id): void
{
    $product = wc_get_product($product_id);
    if (!$product) {
        return;
    }

    $title = get_the_title($product_id);
    $location = graana_product_meta($product_id, '_location', 'Pakistan');
    $area = graana_product_meta($product_id, '_area', '');
    $bedrooms = graana_product_meta($product_id, '_bedrooms', '');
    $bathrooms = graana_product_meta($product_id, '_bathrooms', '');
    $deal_type = graana_product_meta($product_id, '_deal_type', 'For Sale');
    $image_url = graana_product_image_url($product_id);
    ?>
    <article class="property-card">
        <a class="property-card__image" href="<?php echo esc_url(get_permalink($product_id)); ?>" aria-label="<?php echo esc_attr(sprintf(__('View %s', 'graana-local'), $title)); ?>">
            <img src="<?php echo esc_url($image_url); ?>" alt="<?php echo esc_attr($title . ' property in ' . $location); ?>" width="1000" height="660" loading="lazy">
            <span class="property-card__badge"><?php echo esc_html($deal_type); ?></span>
            <span class="property-card__heart" aria-hidden="true">♡</span>
        </a>
        <div class="property-card__body">
            <div class="property-card__price-row">
                <p class="property-card__price"><?php echo wp_kses_post($product->get_price_html()); ?></p>
                <span class="property-card__kind"><?php echo wp_kses_post(wc_get_product_category_list($product_id, ', ', '', '')); ?></span>
            </div>
            <h3><a href="<?php echo esc_url(get_permalink($product_id)); ?>"><?php echo esc_html($title); ?></a></h3>
            <ul class="property-card__facts" aria-label="Property details">
                <?php if ($bedrooms !== '') : ?><li><span aria-hidden="true">▦</span> <?php echo esc_html($bedrooms); ?> beds</li><?php endif; ?>
                <?php if ($bathrooms !== '') : ?><li><span aria-hidden="true">◌</span> <?php echo esc_html($bathrooms); ?> baths</li><?php endif; ?>
                <?php if ($area !== '') : ?><li><span aria-hidden="true">⌗</span> <?php echo esc_html($area); ?></li><?php endif; ?>
            </ul>
            <p class="property-card__location"><span aria-hidden="true">⌖</span> <?php echo esc_html($location); ?></p>
        </div>
    </article>
    <?php
}

function graana_get_products(array $args = []): array
{
    if (!function_exists('wc_get_products')) {
        return [];
    }

    $defaults = ['status' => 'publish', 'limit' => 6, 'orderby' => 'date', 'order' => 'DESC', 'return' => 'ids'];
    return wc_get_products(array_merge($defaults, $args));
}

function graana_shop_url(): string
{
    $shop_page_id = function_exists('wc_get_page_id') ? wc_get_page_id('shop') : 0;
    return $shop_page_id > 0 ? (string) get_permalink($shop_page_id) : home_url('/shop/');
}
