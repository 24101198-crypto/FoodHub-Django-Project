# FoodHub Project Testing Report

## Project Overview

**Project Name:** FoodHub - Online Food Ordering System

**Testing Type:** Functional Testing and User Interface Testing

**Testing Environment:** Localhost (Django Development Server)

**Website URL:** http://127.0.0.1:8000/

---

## 1. Account Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Customer Registration | New customer account should be created successfully. | Not tested yet. | Pending |
| Customer Login | Customer should be able to log in successfully. | Not tested yet. | Pending |
| Customer Logout | Customer should be able to log out successfully. | Not tested yet. | Pending |

## 2. Restaurant Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Restaurant List | All available restaurants should be displayed. | Five restaurants are displayed on the homepage. | Pass |
| Restaurant Details | Restaurant details should open when clicking a restaurant. | Not tested yet. | Pending |

## 3. Food Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Food List | Available food items should be displayed. | Eight popular food items are displayed on the homepage. | Pass |
| Food Details | Food details should open when selecting a food item. | Not tested yet. | Pending |
| Food Images | Restaurant and food images should load correctly. | Image links are visible, but image loading needs verification. | Pending |

## 4. CRUD Testing (Staff Access)

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Add Food | Staff should be able to add a new food item. | Not tested yet. | Pending |
| Edit Food | Staff should be able to update an existing food item. | Not tested yet. | Pending |
| Delete Food | Staff should be able to delete a food item. | Not tested yet. | Pending |

## 5. Order Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Checkout | Customer should be able to proceed to checkout. | Not tested yet. | Pending |
| Order Placement | Customer should be able to place an order successfully. | Not tested yet. | Pending |
| My Orders | Customer should be able to view their previous orders. | Not tested yet. | Pending |

## 6. Access Control Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Customer Access | Normal customers should not access staff-only food management pages. | Not tested yet. | Pending |

## 7. Admin Testing

| Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|
| Admin Login | Admin should be able to log in to the Django admin panel. | Not tested yet. | Pending |
| Model Management | Admin should be able to manage Restaurant and Food models. | Not tested yet. | Pending |

---

## Bugs Found

No confirmed bugs have been reported yet.

Some features are still pending testing. Any bugs discovered during further testing will be documented here.

## Conclusion

The FoodHub homepage was opened successfully on the local development server.

Five restaurants and eight popular food items were displayed on the homepage.

Further testing is required to verify account management, restaurant and food details, food images, staff CRUD operations, order placement, access control, and admin functionality.

**Overall Testing Status:** Partially Tested.

