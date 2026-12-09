#!/bin/bash
# Script to create 20 WooCommerce products for Graana real estate website

# Product data - Graana real estate themed
# At least 5 must contain "Lahore" as search keyword
# Two "Test <roll number>" products

declare -a PRODUCTS=(
  "House for Sale in DHA Lahore:45000000:Houses:5:3:10 marla:DHA Lahore:For Sale"
  "Luxury Apartment in Islamabad:85000000:Apartments:3:2:2000 sq ft:Islamabad:For Sale"
  "Residential Plot in Bahria Town:12000000:Residential Plots:0:0:1 kanal:Bahria Town:For Sale"
  "Commercial Property in Gulberg:250000000:Commercial Properties:0:0:5000 sq ft:Gulberg:For Sale"
  "House for Rent in Lahore:150000:Houses:3:2:10 marla:Lahore:For Rent"
  "Apartment for Rent in Islamabad:80000:Apartments:2:1:1200 sq ft:Islamabad:For Rent"
  "Plot for Rent in Bahria Town:50000:Residential Plots:0:0:2 kanal:Bahria Town:For Rent"
  "Office Space in DHA Karachi:3500000:Commercial Properties:0:2:2500 sq ft:DHA Karachi:For Rent"
  "Villa in DHA Islamabad:120000000:Houses:6:4:1 kanal:DHA Islamabad:For Sale"
  "Mall in Gulberg:850000000:Commercial Properties:0:5:10000 sq ft:Gulberg:For Sale"
  "Lahore House 1:50000000:Houses:4:3:10 marla:Lahore:For Sale"
  "Lahore House 2:52000000:Houses:3:2:10 marla:Lahore:For Sale"
  "Lahore House 3:48000000:Houses:5:3:10 marla:Lahore:For Sale"
  "Lahore Apartment 1:35000000:Apartments:2:2:1500 sq ft:Lahore:For Sale"
  "Lahore Apartment 2:37000000:Apartments:3:2:1800 sq ft:Lahore:For Sale"
  "Lahore Apartment 3:33000000:Apartments:2:1:1200 sq ft:Lahore:For Sale"
  "Test StudentID-1:1000000:Houses:2:2:10 marla:Lahore:For Sale"
  "Test StudentID-2:1100000:Apartments:3:2:1500 sq ft:Islamabad:For Sale"
  "Lahore Plot 1:15000000:Residential Plots:0:0:2 kanal:Bahria Town:For Sale"
  "Lahore Plot 2:16000000:Residential Plots:0:0:2 kanal:Bahria Town:For Sale"
  "Lahore Plot 3:14000000:Residential Plots:0:0:1 kanal:Bahria Town:For Sale"
)

# Base command
BASE_CMD="wp post create --porcelain --post_title='__TITLE__' --post_status=publish --post_type=product --allow-root"

count=0
for entry in "${PRODUCTS[@]}"; do
  IFS=':' read -r name price category bedrooms bathrooms area location type <<< "$entry"

  # Replace title placeholder
  title_cmd=$(echo "$BASE_CMD" | sed "s|__TITLE__|$name|g")

  result=$(sh -c "$title_cmd" 2>/dev/null)

  # Get the post ID
  post_id=$(echo "$result" | tail -1)

  if [ -n "$post_id" ] && [ "$post_id" != "0" ]; then
    # Update price meta
    wp post meta update "$post_id" _price "$price" --allow-root 2>/dev/null
    wp post meta update "$post_id" _regular_price "$price" --allow-root 2>/dev/null

    # Set SKU
    sku=$(echo "$name" | tr -d ' ')
    wp post meta update "$post_id" _sku "$sku" --allow-root 2>/dev/null

    # Set bedrooms if > 0
    if [ "$bedrooms" != "0" ]; then
      wp post meta update "$post_id" _bedrooms "$bedrooms" --allow-root 2>/dev/null
    fi

    # Set bathrooms if > 0
    if [ "$bathrooms" != "0" ]; then
      wp post meta update "$post_id" _bathrooms "$bathrooms" --allow-root 2>/dev/null
    fi

    # Set area
    wp post meta update "$post_id" _area "$area" --allow-root 2>/dev/null

    # Set location
    wp post meta update "$post_id" _location "$location" --allow-root 2>/dev/null

    # Set product type
    wp post meta update "$post_id" _product_type "$type" --allow-root 2>/dev/null

    # Add to category
    wp term get "$category" name product_cat --allow-root 2>/dev/null
    cat_id=$(wp term get "$category" name product_cat --allow-root 2>/dev/null | grep -oP 'ID: \K[0-9]+' || true)
    if [ -n "$cat_id" ]; then
      wp term set --all "$post_id" product_cat "$cat_id" --allow-root 2>/dev/null
    fi

    echo "Created: $name (ID: $post_id)"
    count=$((count + 1))
  else
    echo "FAILED: $name"
  fi

  # Small delay to avoid overwhelming
  sleep 1
done

echo ""
echo "Total products created: $count"