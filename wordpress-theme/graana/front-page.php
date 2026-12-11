<?php
get_header();
$featured_products = graana_get_products(['limit' => 6]);
$lahore_products = graana_get_products(['limit' => 4, 'meta_key' => '_location', 'meta_value' => 'Lahore', 'meta_compare' => 'LIKE']);
?>
<main id="main-content">
    <section class="hero">
        <div class="hero__wash" aria-hidden="true"></div>
        <div class="hero__inner">
            <p class="eyebrow"><span class="eyebrow__dot"></span> GRAANA · BUY · RENT · SELL</p>
            <h1>Find a place<br>to <span>belong.</span></h1>
            <p class="hero__copy">Explore homes, apartments and plots across Pakistan’s most loved cities.</p>
            <div class="search-panel">
                <div class="search-panel__tabs" aria-label="Property purpose"><span class="is-active">Buy</span><span>Rent</span><span>Invest</span></div>
                <form class="property-search" role="search" method="get" action="<?php echo esc_url(home_url('/')); ?>">
                    <label class="search-field"><span aria-hidden="true">⌖</span><span class="screen-reader-text">City or area</span><input type="search" name="s" placeholder="Search city or area, e.g. Lahore" value="<?php echo esc_attr(get_search_query()); ?>" autocomplete="off" required></label>
                    <input type="hidden" name="post_type" value="product">
                    <button class="button button--primary" type="submit">Search properties <span aria-hidden="true">→</span></button>
                </form>
                <div class="search-panel__filters"><a href="<?php echo esc_url(home_url('/product-category/houses/')); ?>">Houses</a><a href="<?php echo esc_url(home_url('/product-category/apartments/')); ?>">Apartments</a><a href="<?php echo esc_url(home_url('/product-category/residential-plots/')); ?>">Plots</a><a href="<?php echo esc_url(home_url('/product-category/commercial-properties/')); ?>">Commercial</a></div>
            </div>
            <div class="hero__proof"><span>● 20+ listings</span><span>● 4 property categories</span><span>● Properties across Pakistan</span></div>
        </div>
        <div class="hero__image" role="img" aria-label="Modern house surrounded by greenery"></div>
    </section>

    <section class="city-strip" id="popular-cities" aria-label="Popular cities">
        <div class="section-shell city-strip__inner"><p>Explore properties in</p>
            <div class="city-links">
                <?php foreach (['Islamabad', 'Rawalpindi', 'Lahore', 'Karachi', 'Peshawar'] as $city) : ?>
                    <a href="<?php echo esc_url(add_query_arg(['s' => $city, 'post_type' => 'product'], home_url('/'))); ?>"><span class="city-pin" aria-hidden="true">⌖</span><?php echo esc_html($city); ?><span aria-hidden="true">↗</span></a>
                <?php endforeach; ?>
            </div>
        </div>
    </section>

    <section class="section-shell section-block" id="property-types">
        <div class="section-heading"><div><p class="eyebrow">YOUR NEXT MOVE</p><h2>Make room for what’s next.</h2><p>Choose the kind of property that fits your plans.</p></div><a class="text-link" href="<?php echo esc_url(graana_shop_url()); ?>">View all properties <span aria-hidden="true">→</span></a></div>
        <div class="type-grid">
            <?php
            $types = [
                ['Houses', 'Family homes in sought-after neighborhoods', 'property-house-1.jpg', 'houses'],
                ['Apartments', 'Comfortable city living, from studios to penthouses', 'property-apartment-1.jpg', 'apartments'],
                ['Residential plots', 'Find the right place to build your future', 'property-plot.jpg', 'residential-plots'],
                ['Commercial', 'Workspaces and investment opportunities', 'property-commercial.jpg', 'commercial-properties'],
            ];
            foreach ($types as [$label, $copy, $image, $slug]) : ?>
                <a class="type-card" href="<?php echo esc_url(home_url('/product-category/' . $slug . '/')); ?>">
                    <img src="<?php echo esc_url(get_template_directory_uri() . '/assets/images/' . $image); ?>" alt="" width="1000" height="660" loading="lazy">
                    <span class="type-card__overlay"></span><span class="type-card__copy"><strong><?php echo esc_html($label); ?></strong><span><?php echo esc_html($copy); ?></span></span><span class="type-card__arrow" aria-hidden="true">↗</span>
                </a>
            <?php endforeach; ?>
        </div>
    </section>

    <section class="featured-section" id="featured">
        <div class="section-shell section-block">
            <div class="section-heading"><div><p class="eyebrow">HAND-PICKED FOR YOU</p><h2>Featured properties</h2><p>Explore homes and spaces selected from our local catalog.</p></div><a class="text-link" href="<?php echo esc_url(graana_shop_url()); ?>">Browse the collection <span aria-hidden="true">→</span></a></div>
            <?php if ($featured_products) : ?><div class="property-grid"><?php foreach ($featured_products as $product_id) { graana_product_card((int) $product_id); } ?></div><?php else : ?><p class="empty-state">Listings are being prepared. Please check back soon.</p><?php endif; ?>
        </div>
    </section>

    <section class="section-shell section-block city-feature">
        <div class="city-feature__intro"><p class="eyebrow">START WITH THE CITY</p><h2>Find your corner of Lahore.</h2><p>Browse houses, apartments and plots in one of Pakistan’s busiest property markets.</p><a class="button button--dark" href="<?php echo esc_url(add_query_arg(['s' => 'Lahore', 'post_type' => 'product'], home_url('/'))); ?>">Explore Lahore <span aria-hidden="true">→</span></a></div>
        <div class="city-feature__list">
            <?php if ($lahore_products) : foreach ($lahore_products as $product_id) { graana_product_card((int) $product_id); } else : ?><p class="empty-state">No Lahore listings found yet.</p><?php endif; ?>
        </div>
    </section>

    <section class="closing-cta"><div class="closing-cta__inner"><div><p class="eyebrow">A BETTER WAY HOME</p><h2>Your next chapter starts here.</h2><p>Search trusted local listings and find the property that feels right.</p></div><a class="button button--primary" href="<?php echo esc_url(graana_shop_url()); ?>">Browse properties <span aria-hidden="true">→</span></a></div></section>
</main>
<?php get_footer(); ?>
