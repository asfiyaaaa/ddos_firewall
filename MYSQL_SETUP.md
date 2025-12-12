# MySQL Workbench Connection Guide

## Step 1: Open MySQL Workbench

1. Launch **MySQL Workbench** on your computer
2. You should see your existing MySQL connections in the home screen

## Step 2: Connect to MySQL Server

1. Click on an existing connection (usually named "Local instance MySQL" or similar)
   - OR click the **"+"** button to create a new connection
2. Enter your MySQL credentials:
   - **Connection Name**: `DDoS Firewall Local` (or any name you prefer)
   - **Hostname**: `localhost` (or `127.0.0.1`)
   - **Port**: `3306`
   - **Username**: `root` (or your MySQL username)
   - **Password**: Click "Store in Keychain" and enter your MySQL password
3. Click **"Test Connection"** to verify it works
4. Click **"OK"** to save the connection

## Step 3: Create the Database

1. Once connected, you'll see the MySQL Workbench interface
2. In the **Navigator** panel (left side), you'll see your schemas
3. Right-click in the **Schemas** area and select **"Create Schema"**
4. Enter the schema name: `ddos_firewall`
5. Click **"Apply"** and then **"Finish"**

   **OR** use SQL directly:
   - Click on the SQL tab (or press `Ctrl+Shift+Enter`)
   - Type: `CREATE DATABASE ddos_firewall;`
   - Click the execute button (⚡) or press `Ctrl+Enter`

## Step 4: Configure Your .env File

1. Open the `.env` file in your project root directory
2. Update the database credentials:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root              # Your MySQL username
DB_PASSWORD=your_password # Your MySQL password (leave empty if no password)
DB_NAME=ddos_firewall
```

**Important**: 
- If your MySQL root user has no password, leave `DB_PASSWORD=` empty
- If you have a password, enter it: `DB_PASSWORD=mypassword123`

## Step 5: Test the Connection

1. Restart your FastAPI server (stop and start again)
2. The application will automatically create all necessary tables
3. Check the console output - you should see:
   ```
   [OK] Database tables initialized successfully
   ```

## Step 6: Verify in MySQL Workbench

1. In MySQL Workbench, refresh the schemas (right-click → Refresh All)
2. Expand the `ddos_firewall` database
3. You should see these tables:
   - `request_logs`
   - `blocked_ips`
   - `attack_patterns`

## Troubleshooting

### Error: "Access denied for user 'root'@'localhost'"
- **Solution**: Check your MySQL password in the `.env` file
- Make sure the password matches your MySQL root password

### Error: "Unknown database 'ddos_firewall'"
- **Solution**: Create the database first (Step 3)

### Error: "Can't connect to MySQL server"
- **Solution**: 
  - Make sure MySQL server is running
  - Check if MySQL service is running: Open Services (Windows) and look for "MySQL"
  - Verify the host and port in `.env` file

### Connection works but tables not created
- **Solution**: 
  - Check the server console for errors
  - Manually run: `python backend/database/init_db.py`

## Viewing Data in MySQL Workbench

Once connected and running:
1. Select the `ddos_firewall` database in the Navigator
2. Expand **Tables**
3. Right-click on any table (e.g., `request_logs`)
4. Select **"Select Rows - Limit 1000"** to view the data
5. You'll see real-time request logs, blocked IPs, and attack patterns

## Connection String Format

Your application uses this connection format:
```
mysql+pymysql://username:password@host:port/database_name
```

Example:
```
mysql+pymysql://root:mypassword@localhost:3306/ddos_firewall
```



