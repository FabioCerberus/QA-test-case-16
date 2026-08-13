#1. Launch browser
#2. Navigate to url 'http://automationexercise.com'
#3. Verify that home page is visible successfully
#4. Click 'View Product' for any product on home page
#5. Verify product detail is opened
#6. Increase quantity to 4
#7. Click 'Add to cart' button
#8. Click 'View Cart' button
#9. Verify that product is displayed in cart page with exact quantity

from playwright.sync_api import sync_playwright, expect

def test_verify_product_quantity_in_cart():
    with (sync_playwright() as p):
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        product_id = 2
        quantity = "5"


        page.goto("https://automationexercise.com")
        expect(page).to_have_title("Automation Exercise")

        #page.locator('a[href="/product_details/1"]').get_by_role("link", name="View Product").click()
        #This is how I did it the first time and it didn't work. Remember that the href already is the link
        page.locator(f'a[href="/product_details/{product_id}"]').click()


        expect(page).to_have_title("Automation Exercise - Product Details")

        page.locator("#quantity").fill(quantity)

        page.get_by_role("button", name="Add to cart").click()

        page.locator("#cartModal").locator('a[href="/view_cart"]').click()

        #How to expect a specific part to have a specific text
        expect(page.locator(".cart_quantity")).to_contain_text(quantity)

        browser.close()

