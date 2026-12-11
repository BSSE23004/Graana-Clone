<footer class="site-footer" id="contact">
    <div class="site-footer__main">
        <div class="site-footer__brand">
            <a class="brand" href="<?php echo esc_url(home_url('/')); ?>"><span class="brand__mark" aria-hidden="true">G</span><span class="brand__name">Graana<span>.com</span></span></a>
            <p>Pakistan’s property marketplace. Find a place to call home, or the right space for what comes next.</p>
        </div>
        <div><h2>Explore</h2><a href="<?php echo esc_url(graana_shop_url()); ?>">Properties for sale</a><a href="#popular-cities">Popular cities</a><a href="#property-types">Property types</a></div>
        <div><h2>Property types</h2><a href="<?php echo esc_url(home_url('/product-category/houses/')); ?>">Houses</a><a href="<?php echo esc_url(home_url('/product-category/apartments/')); ?>">Apartments</a><a href="<?php echo esc_url(home_url('/product-category/residential-plots/')); ?>">Plots</a></div>
        <div><h2>Contact</h2><a href="mailto:hello@graana.local">hello@graana.local</a><p>Islamabad · Lahore · Karachi</p></div>
    </div>
    <div class="site-footer__bottom"><span>© <?php echo esc_html(wp_date('Y')); ?> Graana.com</span><span>Local WooCommerce property marketplace</span></div>
</footer>
<?php wp_footer(); ?>
</body>
</html>
