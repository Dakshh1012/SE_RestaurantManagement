import streamlit as st
from auth import init_auth_session, logout, render_login_page

# Initialize authentication
init_auth_session()

# Page configuration
st.set_page_config(
    page_title="Restaurant Management System",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Check if user is authenticated
if not st.session_state.authenticated:
    render_login_page()
    import sys
    sys.exit()

# Disable caching to always get fresh data
@st.cache_data(ttl=0)
def get_fresh_data():
    return None

# Keep the session persistent - don't clear on rerun

# Custom CSS for better styling
st.markdown("""
    <style>
    :root {
        --primary-color: #FF6B6B;
        --secondary-color: #4ECDC4;
        --success-color: #95E1D3;
        --warning-color: #F7B731;
        --danger-color: #EE5A6F;
        --light-bg: #F8F9FA;
    }
    
    .main-header {
        background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%);
        color: white;
        padding: 30px;
        border-radius: 10px;
        margin-bottom: 30px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        border-left: 4px solid #FF6B6B;
        margin-bottom: 15px;
    }
    
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        margin-bottom: 15px;
    }
    
    .success-box {
        background: #d4edda;
        padding: 15px;
        border-radius: 5px;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin-bottom: 10px;
    }
    
    .error-box {
        background: #f8d7da;
        padding: 15px;
        border-radius: 5px;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.markdown("# 🍽️ Restaurant Management System")
st.sidebar.markdown(f"**👤 Logged in as:** {st.session_state.username}")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate to:",
    [
        "🏠 Dashboard",
        "📅 Reservations",
        "🍽️ Menu Management",
        "📦 Orders",
        "👨‍💼 Staff Panel",
        "👤 Admin Panel",
        "💾 Database Viewer"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("Restaurant Management System v1.0")

# Logout button
if st.sidebar.button("🚪 Logout", use_container_width=True):
    logout()
    st.rerun()

# Main content area
if page == "🏠 Dashboard":
    st.markdown('<div class="main-header"><h1>🏠 Dashboard</h1><p>Welcome to Restaurant Management System</p></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        try:
            res = requests.get(f"{BASE_URL}/reservations")
            count = len(res.json()) if res.status_code == 200 else 0
            st.markdown(f'<div class="stat-card"><h3>{count}</h3><p>Total Reservations</p></div>', unsafe_allow_html=True)
        except:
            st.markdown(f'<div class="stat-card"><h3>-</h3><p>Reservations</p></div>', unsafe_allow_html=True)
    
    with col2:
        try:
            res = requests.get(f"{BASE_URL}/menu")
            count = len(res.json()) if res.status_code == 200 else 0
            st.markdown(f'<div class="stat-card"><h3>{count}</h3><p>Menu Items</p></div>', unsafe_allow_html=True)
        except:
            st.markdown(f'<div class="stat-card"><h3>-</h3><p>Menu Items</p></div>', unsafe_allow_html=True)
    
    with col3:
        try:
            res = requests.get(f"{BASE_URL}/order/view")
            count = len(res.json()) if res.status_code == 200 else 0
            st.markdown(f'<div class="stat-card"><h3>{count}</h3><p>Total Orders</p></div>', unsafe_allow_html=True)
        except:
            st.markdown(f'<div class="stat-card"><h3>-</h3><p>Orders</p></div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown(f'<div class="stat-card"><h3>✓</h3><p>System Status</p></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.subheader("📊 Quick Stats")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("#### Recent Activity")
        st.info("✅ System is running smoothly")
    
    with col2:
        st.markdown("#### System Health")
        st.success("🟢 All services operational")

elif page == "📅 Reservations":
    st.markdown('<div class="main-header"><h1>📅 Reservations</h1></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    tab1, tab2, tab3, tab4 = st.tabs(["Create", "View", "Modify", "Cancel"])
    
    with tab1:
        st.subheader("Create New Reservation")
        col1, col2 = st.columns(2)
        
        with col1:
            user_id = st.number_input("Customer ID", min_value=1, key="res_create_user_id")
        with col2:
            reservation_date = st.date_input("Reservation Date", key="res_create_date")
        
        if st.button("✅ Create Reservation", use_container_width=True):
            try:
                data = {
                    "user_id": int(user_id),
                    "datetime": str(reservation_date)
                }
                response = requests.post(f"{BASE_URL}/reservations", json=data)
                if response.status_code == 201:
                    st.success("✅ Reservation created successfully!")
                else:
                    st.error("❌ Failed to create reservation")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    with tab2:
        st.subheader("View All Reservations")
        if st.button("🔄 Refresh Reservations", use_container_width=True):
            try:
                response = requests.get(f"{BASE_URL}/reservations")
                if response.status_code == 200:
                    reservations = response.json()
                    if reservations:
                        st.dataframe(reservations, use_container_width=True)
                    else:
                        st.info("No reservations found")
                else:
                    st.error("Failed to fetch reservations")
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab3:
        st.subheader("Modify Reservation")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            res_id = st.number_input("Reservation ID", min_value=1, key="res_modify_id")
        with col2:
            new_date = st.date_input("New Date", key="res_modify_date")
        with col3:
            status = st.selectbox("Status", ["confirmed", "pending", "canceled"], key="res_modify_status")
        
        if st.button("💾 Update Reservation", use_container_width=True):
            try:
                data = {"datetime": str(new_date), "status": status}
                response = requests.put(f"{BASE_URL}/reservations/{res_id}", json=data)
                if response.status_code == 200:
                    st.success("✅ Reservation updated!")
                else:
                    st.error("❌ Failed to update")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    with tab4:
        st.subheader("Cancel Reservation")
        res_id = st.number_input("Reservation ID to Cancel", min_value=1, key="res_cancel_id")
        
        if st.button("🗑️ Cancel Reservation", use_container_width=True, type="secondary"):
            try:
                response = requests.delete(f"{BASE_URL}/reservations/{res_id}")
                if response.status_code == 200:
                    st.success("✅ Reservation canceled!")
                else:
                    st.error("❌ Failed to cancel")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

elif page == "🍽️ Menu Management":
    st.markdown('<div class="main-header"><h1>🍽️ Menu Management</h1></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    if st.button("📋 View Menu", use_container_width=True):
        try:
            response = requests.get(f"{BASE_URL}/menu")
            if response.status_code == 200:
                menu = response.json()
                if menu:
                    df_menu = []
                    for item in menu:
                        df_menu.append({
                            "ID": item["id"],
                            "Name": item["name"],
                            "Price": f"${item['price']:.2f}"
                        })
                    st.dataframe(df_menu, use_container_width=True)
                else:
                    st.info("No menu items available")
            else:
                st.error("Failed to fetch menu")
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif page == "📦 Orders":
    st.markdown('<div class="main-header"><h1>📦 Orders</h1></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    tab1, tab2 = st.tabs(["Place Order", "View Orders"])
    
    with tab1:
        st.subheader("Place New Order")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            user_id = st.number_input("Customer ID", min_value=1, key="order_user_id_new")
        with col2:
            item_id = st.number_input("Item ID", min_value=1, key="order_item_id_new")
        with col3:
            quantity = st.number_input("Quantity", min_value=1, key="order_qty_new")
        
        if st.button("✅ Place Order", use_container_width=True):
            try:
                data = {
                    "user_id": int(user_id),
                    "item_id": int(item_id),
                    "item_name": "Menu Item",
                    "quantity": int(quantity)
                }
                response = requests.post(f"{BASE_URL}/order", json=data)
                if response.status_code == 201:
                    st.success("✅ Order placed successfully!")
                else:
                    st.error("❌ Failed to place order")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    with tab2:
        st.subheader("View All Orders")
        if st.button("🔄 Refresh Orders", use_container_width=True):
            try:
                response = requests.get(f"{BASE_URL}/order/view")
                if response.status_code == 200:
                    orders = response.json()
                    if orders:
                        st.dataframe(orders, use_container_width=True)
                    else:
                        st.info("No orders found")
                else:
                    st.error("Failed to fetch orders")
            except Exception as e:
                st.error(f"Error: {str(e)}")

elif page == "👨‍💼 Staff Panel":
    st.markdown('<div class="main-header"><h1>👨‍💼 Staff Panel</h1></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    tab1, tab2 = st.tabs(["View Details", "Edit Details"])
    
    with tab1:
        st.subheader("Restaurant Details")
        if st.button("🔄 Refresh Details", use_container_width=True):
            try:
                response = requests.get(f"{BASE_URL}/restaurant_details")
                if response.status_code == 200:
                    details = response.json()
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Restaurant Name", details.get("name", "N/A"))
                    with col2:
                        st.metric("Location", details.get("location", "N/A"))
                    with col3:
                        st.metric("Contact", details.get("contact", "N/A"))
                else:
                    st.error("Failed to fetch details")
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    with tab2:
        st.subheader("Edit Restaurant Details")
        try:
            response = requests.get(f"{BASE_URL}/restaurant_details")
            if response.status_code == 200:
                details = response.json()
                
                col1, col2 = st.columns(2)
                
                with col1:
                    name = st.text_input("Restaurant Name", value=details.get("name", ""), key="staff_edit_name")
                with col2:
                    location = st.text_input("Location", value=details.get("location", ""), key="staff_edit_location")
                
                contact = st.text_input("Contact Number", value=details.get("contact", ""), key="staff_edit_contact")
                
                if st.button("💾 Save Changes", use_container_width=True):
                    try:
                        data = {"name": name, "location": location, "contact": contact}
                        response = requests.put(f"{BASE_URL}/restaurant_details", json=data)
                        if response.status_code == 200:
                            st.success("✅ Details updated successfully!")
                        else:
                            st.error("❌ Failed to update")
                    except Exception as e:
                        st.error(f"❌ Error: {str(e)}")
            else:
                st.error("Failed to load restaurant details")
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif page == "👤 Admin Panel":
    st.markdown('<div class="main-header"><h1>👤 Admin Panel - User Management</h1></div>', unsafe_allow_html=True)
    
    import requests
    BASE_URL = "http://127.0.0.1:5000"
    
    tab1, tab2, tab3 = st.tabs(["Create User", "Update User", "Delete User"])
    
    with tab1:
        st.subheader("Create New User")
        col1, col2 = st.columns(2)
        
        with col1:
            username = st.text_input("Username", key="admin_create_username")
        with col2:
            password = st.text_input("Password", type="password", key="admin_create_password")
        
        if st.button("✅ Create User", use_container_width=True):
            if username and password:
                try:
                    data = {"username": username, "password": password}
                    response = requests.post(f"{BASE_URL}/users", json=data)
                    if response.status_code == 201:
                        st.success("✅ User created successfully!")
                    else:
                        st.error("❌ Failed to create user")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            else:
                st.warning("⚠️ Please enter both username and password")
    
    with tab2:
        st.subheader("Update User")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            user_id = st.number_input("User ID", min_value=1, key="admin_update_id")
        with col2:
            new_username = st.text_input("New Username", key="admin_update_username")
        with col3:
            new_password = st.text_input("New Password", type="password", key="admin_update_password")
        
        if st.button("💾 Update User", use_container_width=True):
            if user_id and new_username and new_password:
                try:
                    data = {"username": new_username, "password": new_password}
                    response = requests.put(f"{BASE_URL}/users/{user_id}", json=data)
                    if response.status_code == 200:
                        st.success("✅ User updated successfully!")
                    else:
                        st.error("❌ Failed to update user")
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
            else:
                st.warning("⚠️ Please fill all fields")
    
    with tab3:
        st.subheader("Delete User")
        user_id = st.number_input("User ID to Delete", min_value=1, key="admin_delete_id")
        
        if st.button("🗑️ Delete User", use_container_width=True, type="secondary"):
            try:
                response = requests.delete(f"{BASE_URL}/users/{user_id}")
                if response.status_code == 200:
                    st.success("✅ User deleted successfully!")
                else:
                    st.error("❌ Failed to delete user")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")

elif page == "💾 Database Viewer":
    st.markdown('<div class="main-header"><h1>💾 Database Viewer</h1></div>', unsafe_allow_html=True)
    
    st.info("📊 View all database tables and their contents")
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("🔄 Refresh", key="db_refresh"):
            st.rerun()
    
    try:
        import sqlite3
        import os
        
        # Use absolute path for database
        db_path = os.path.join(os.path.dirname(__file__), "instance", "restaurant.db")
        
        st.write(f"**Database Path:** `{db_path}`")
        st.write(f"**Database Exists:** {os.path.exists(db_path)}")
        
        if not os.path.exists(db_path):
            st.error(f"❌ Database not found at {db_path}")
            st.info("Make sure the Flask backend has been run at least once.")
        else:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            
            # Get all table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            st.write(f"**Tables Found:** {len(tables)}")
            
            if tables:
                table_names = [table[0] for table in tables]
                st.write(f"**Table Names:** {table_names}")
                
                selected_table = st.selectbox("Select Table", table_names, key="table_select")
                
                st.write(f"**Selected Table:** {selected_table}")
                
                if selected_table:
                    try:
                        # Handle SQL keywords by using bracket notation
                        query = f"SELECT * FROM [{selected_table}]"
                        st.write(f"**Query:** `{query}`")
                        
                        cursor.execute(query)
                        columns = [description[0] for description in cursor.description]
                        rows = cursor.fetchall()
                        
                        st.write(f"**Columns:** {columns}")
                        st.write(f"**Rows:** {len(rows)}")
                        
                        st.subheader(f"📋 {selected_table.upper()}")
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Records", len(rows))
                        with col2:
                            st.metric("Columns", len(columns))
                        with col3:
                            if st.button("Export to CSV", key=f"export_{selected_table}"):
                                import csv
                                csv_data = "\n".join([",".join(columns)] + [",".join(str(v) for v in row) for row in rows])
                                st.download_button(
                                    label="Download CSV",
                                    data=csv_data,
                                    file_name=f"{selected_table}.csv",
                                    mime="text/csv"
                                )
                        
                        st.markdown("---")
                        
                        if rows:
                            df = []
                            for row in rows:
                                df.append(dict(zip(columns, row)))
                            st.dataframe(df, use_container_width=True, hide_index=True)
                        else:
                            st.info(f"No records in {selected_table} table yet.")
                    except Exception as query_error:
                        st.error(f"❌ Query Error: {str(query_error)}")
            else:
                st.warning("No tables found in database")
            
            conn.close()
    except Exception as e:
        st.error(f"❌ Error accessing database: {str(e)}")
        import traceback
        st.error(traceback.format_exc())
        st.info("Make sure your Flask app is running and the database file exists at `instance/restaurant.db`")
