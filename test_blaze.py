from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time, random, os


service = Service("C:\\koding\\qa\\selenium\\1\\msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.maximize_window()
wait = WebDriverWait(driver, 15)

BASE_URL = "https://www.demoblaze.com/"
username = f"user{random.randint(1000,9999)}"
password = "Test1234"
os.makedirs("screenshots", exist_ok=True)


def log(msg):
    print(f"[INFO] {msg}")

def screenshot(name):
    driver.save_screenshot(f"screenshots/{name}.png")

def safe_click(by, value):
    try:
        el = wait.until(EC.element_to_be_clickable((by, value)))
        el.click()
        return True
    except Exception as e:
        print(f"[ERROR] Gagal klik {value}: {e}")
        return False

def alert_accept():
    try:
        driver.switch_to.alert.accept()
    except:
        pass

# === TEST CASE 1: BUKA WEBSITE ===
log("Membuka website DemoBlaze...")
driver.get(BASE_URL)
assert "STORE" in driver.title
screenshot("home_page")
time.sleep(2)

# === TEST CASE 2: SIGN UP POSITIF ===
log("Sign Up positif")
safe_click(By.ID, "signin2")
wait.until(EC.visibility_of_element_located((By.ID, "sign-username")))
driver.find_element(By.ID, "sign-username").send_keys(username)
driver.find_element(By.ID, "sign-password").send_keys(password)
safe_click(By.XPATH, "//button[text()='Sign up']")
time.sleep(2)
alert_accept()
screenshot("signup_success")

# === TEST CASE 3: SIGN UP NEGATIF (username sama) ===
log("Sign Up negatif (username duplikat)")
safe_click(By.ID, "signin2")
wait.until(EC.visibility_of_element_located((By.ID, "sign-username")))
driver.find_element(By.ID, "sign-username").send_keys(username)
driver.find_element(By.ID, "sign-password").send_keys(password)
safe_click(By.XPATH, "//button[text()='Sign up']")
time.sleep(2)
alert_accept()
screenshot("signup_duplicate")

# === TEST CASE 4: LOGIN POSITIF ===
log("Login positif")
safe_click(By.ID, "login2")
wait.until(EC.visibility_of_element_located((By.ID, "loginusername")))
driver.find_element(By.ID, "loginusername").send_keys(username)
driver.find_element(By.ID, "loginpassword").send_keys(password)
safe_click(By.XPATH, "//button[text()='Log in']")
wait.until(EC.visibility_of_element_located((By.ID, "nameofuser")))
screenshot("login_success")
time.sleep(2)

# === TEST CASE 5: LOGIN NEGATIF ===
log("Login negatif (password salah)")
safe_click(By.ID, "logout2")
safe_click(By.ID, "login2")
wait.until(EC.visibility_of_element_located((By.ID, "loginusername")))
driver.find_element(By.ID, "loginusername").send_keys(username)
driver.find_element(By.ID, "loginpassword").send_keys("wrongpass")
safe_click(By.XPATH, "//button[text()='Log in']")
time.sleep(2)
alert_accept()
screenshot("login_failed")

# === LOGIN ULANG untuk test berikut ===
safe_click(By.ID, "login2")
wait.until(EC.visibility_of_element_located((By.ID, "loginusername")))
driver.find_element(By.ID, "loginusername").send_keys(username)
driver.find_element(By.ID, "loginpassword").send_keys(password)
safe_click(By.XPATH, "//button[text()='Log in']")
wait.until(EC.visibility_of_element_located((By.ID, "nameofuser")))
time.sleep(2)

# === TEST CASE 6: NAVIGASI KATEGORI DAN HALAMAN ===
kategori = ["Phones", "Laptops", "Monitors"]
for k in kategori:
    safe_click(By.LINK_TEXT, k)
    screenshot(f"category_{k}")
    log(f"Kategori: {k}")
    # navigasi halaman berikutnya jika ada tombol Next
    try:
        next_btn = driver.find_element(By.ID, "next2")
        if next_btn.is_displayed():
            next_btn.click()
            screenshot(f"category_{k}_next")
            log(f"Navigasi halaman berikutnya {k}")
    except NoSuchElementException:
        log(f"Tidak ada halaman berikutnya untuk {k}")
    time.sleep(1)

# === TEST CASE 7: TAMBAH PRODUK KE CART ===
produk_list = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "hrefch")))
produk_list[0].click()
nama_produk = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "name"))).text
safe_click(By.XPATH, "//a[text()='Add to cart']")
time.sleep(2)
alert_accept()
screenshot("add_to_cart")
log(f"Produk ditambahkan ke cart: {nama_produk}")

# === TEST CASE 8: CART & DELETE ===
safe_click(By.ID, "cartur")
wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Place Order']")))
screenshot("view_cart")
log("Melihat halaman cart")
try:
    del_btn = driver.find_element(By.XPATH, "//a[text()='Delete']")
    del_btn.click()
    screenshot("delete_cart_item")
    log("Produk dihapus dari cart")
except NoSuchElementException:
    log("Tidak ada produk untuk dihapus")
time.sleep(2)

# === TEST CASE 9: PLACE ORDER ===
driver.get(BASE_URL)
produk_list = wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "hrefch")))
produk_list[0].click()
safe_click(By.XPATH, "//a[text()='Add to cart']")
time.sleep(2)
alert_accept()
safe_click(By.ID, "cartur")
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Place Order']"))).click()
wait.until(EC.visibility_of_element_located((By.ID, "name")))
driver.find_element(By.ID, "name").send_keys("Manan Hamas")
driver.find_element(By.ID, "country").send_keys("Indonesia")
driver.find_element(By.ID, "city").send_keys("Purwokerto")
driver.find_element(By.ID, "card").send_keys("1234 5678 9876 5432")
driver.find_element(By.ID, "month").send_keys("12")
driver.find_element(By.ID, "year").send_keys("2025")
safe_click(By.XPATH, "//button[text()='Purchase']")
time.sleep(2)
alert_accept()
screenshot("purchase_complete")
log("Pembelian produk berhasil")

# === TEST CASE 10: LOGOUT ===
safe_click(By.ID, "logout2")
screenshot("logout")
log("Logout berhasil")

# === TEST CASE 11: VALIDASI ELEMEN UTAMA ===
driver.get(BASE_URL)
try:
    logo = driver.find_element(By.CLASS_NAME, "navbar-brand")
    assert logo.is_displayed()
    screenshot("validate_logo")
    log("Logo utama tampil")
except Exception as e:
    log(f"Logo tidak tampil: {e}")

log("Semua test case selesai dijalankan")
driver.quit()
