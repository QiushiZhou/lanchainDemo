# Database Table Relationships

## 📊 Core Business Tables

The system includes 7 core business tables:

1. **Customers** - Customer table
2. **Jobs** - Job/Order table  
3. **Trays** - Tray table
4. **Employees** - Employee table
5. **Departments** - Department table
6. **ActivityTypes** - Activity type table
7. **Activities** - Activity record table (core fact table)

---

## 🔗 Relationship Diagram

```
Customers (客户)
    └─ CustomerID
         ↓
Jobs (工作/订单)
    ├─ JobID
    │   ├→ Trays (托盘)
    │   │    └─ TrayID
    │   │         ↓
    │   └→ Activities (活动记录)
    │            ├→ EmployeeID → Employees (员工)
    │            ├→ ActivityTypeID → ActivityTypes (活动类型)
    │            ├→ DepartmentID → Departments (部门)
    │            └→ TrayID → Trays (托盘)
    │
    └─ CustomerID → Customers
```

---

## 📋 Detailed Table Descriptions

### 1. Activities (Activity Record Table) - Core

**Purpose**: Records employee work activities

**Key Fields**:
- `ActivityID` - Primary key
- `EmployeeID` - Employee ID (→ Employees)
- `ActivityTypeID` - Activity type ID (→ ActivityTypes)
- `DateTime` - Activity date and time
- `TrayID` - Tray ID (→ Trays)
- `DepartmentID` - Department ID (→ Departments)
- `JobID` - Job ID (→ Jobs)
- `Pieces` - Number of pieces
- `Homework` - Whether this is homework
- `Rate` - Rate/Price

**Relationships**:
- → Employees (Many-to-One)
- → ActivityTypes (Many-to-One)
- → Departments (Many-to-One)
- → Trays (Many-to-One)
- → Jobs (Many-to-One)

### 2. Employees (Employee Table)

**Purpose**: Stores employee information

**Key Fields**:
- `EmployeeID` - Primary key
- `FirstName` - First name
- `LastName` - Last name
- `HourlyRate` - Hourly wage
- `DepartmentHourlyRate` - Department hourly wage
- `InActive` - Whether inactive

**Referenced by**: Activities table

### 3. Jobs (Job/Order Table)

**Purpose**: Stores job order information

**Key Fields**:
- `JobID` - Primary key
- `JobNumber` - Job number
- `CustomerID` - Customer ID (→ Customers)
- `Active` - Whether active
- `Rate` - Rate/Price
- `StatusID` - Status ID

**Relationships**:
- → Customers (Many-to-One)
- Referenced by Trays (One-to-Many)
- Referenced by Activities (One-to-Many)

### 4. Customers (Customer Table)

**Purpose**: Stores customer information

**Key Fields**:
- `CustomerID` - Primary key
- `Customer` - Customer name

**Referenced by**: Jobs table

### 5. Trays (Tray Table)

**Purpose**: Stores tray/container information

**Key Fields**:
- `TrayID` - Primary key
- `JobID` - Job ID (→ Jobs)
- `TrayNumber` - Tray number
- `Pieces` - Number of pieces
- `Status` - Status

**Relationships**:
- → Jobs (Many-to-One)
- Referenced by Activities (One-to-Many)

### 6. Departments (Department Table)

**Purpose**: Stores department information

**Key Fields**:
- `DepartmentID` - Primary key
- `Department` - Department name

**Referenced by**: Activities table

### 7. ActivityTypes (Activity Type Table)

**Purpose**: Stores activity type definitions

**Key Fields**:
- `ActivityTypeID` - Primary key
- `ActivityType` - Activity type name

**Referenced by**: Activities table

---

## 💡 Common Query Scenarios

### Scenario 1: Query Employee Work Activities

```sql
SELECT 
    e.FirstName + ' ' + e.LastName AS EmployeeName,
    at.ActivityType,
    a.DateTime,
    a.Pieces,
    d.Department
FROM Activities a
LEFT JOIN Employees e ON a.EmployeeID = e.EmployeeID
LEFT JOIN ActivityTypes at ON a.ActivityTypeID = at.ActivityTypeID
LEFT JOIN Departments d ON a.DepartmentID = d.DepartmentID
WHERE a.EmployeeID = ?
```

**Natural Language Questions**:
- "Query all activity records for employee John"
- "Show employee activities with activity types and departments"

### Scenario 2: Query All Jobs for a Customer

```sql
SELECT 
    c.Customer,
    j.JobNumber,
    j.Active,
    COUNT(t.TrayID) AS TrayCount
FROM Jobs j
LEFT JOIN Customers c ON j.CustomerID = c.CustomerID
LEFT JOIN Trays t ON t.JobID = j.JobID
WHERE c.Customer LIKE ?
GROUP BY c.Customer, j.JobNumber, j.Active
```

**Natural Language Questions**:
- "Query all work orders for customer ABC"
- "Show job count and tray count for each customer"

### Scenario 3: Query Complete Job Progress

```sql
SELECT 
    j.JobNumber,
    c.Customer,
    COUNT(DISTINCT t.TrayID) AS TrayCount,
    COUNT(DISTINCT a.ActivityID) AS ActivityCount,
    SUM(a.Pieces) AS TotalPieces
FROM Jobs j
LEFT JOIN Customers c ON j.CustomerID = c.CustomerID
LEFT JOIN Trays t ON t.JobID = j.JobID
LEFT JOIN Activities a ON a.JobID = j.JobID
WHERE j.JobID = ?
GROUP BY j.JobNumber, c.Customer
```

**Natural Language Questions**:
- "Query complete information for job J123"
- "Show tray count and activity count for the job"

### Scenario 4: Count Workload by Department

```sql
SELECT 
    d.Department,
    COUNT(a.ActivityID) AS ActivityCount,
    SUM(a.Pieces) AS TotalPieces,
    COUNT(DISTINCT a.EmployeeID) AS EmployeeCount
FROM Activities a
LEFT JOIN Departments d ON a.DepartmentID = d.DepartmentID
WHERE a.DateTime >= DATEADD(day, -30, GETDATE())
GROUP BY d.Department
ORDER BY TotalPieces DESC
```

**Natural Language Questions**:
- "Count workload for each department in the last 30 days"
- "Show activity count and employee count by department"

### Scenario 5: Employee Performance Statistics

```sql
SELECT 
    e.FirstName + ' ' + e.LastName AS EmployeeName,
    d.Department,
    COUNT(a.ActivityID) AS ActivityCount,
    SUM(a.Pieces) AS TotalPieces,
    AVG(a.Pieces) AS AvgPieces
FROM Employees e
LEFT JOIN Activities a ON a.EmployeeID = e.EmployeeID
LEFT JOIN Departments d ON a.DepartmentID = d.DepartmentID
WHERE a.DateTime >= DATEADD(day, -7, GETDATE())
GROUP BY e.FirstName, e.LastName, d.Department
ORDER BY TotalPieces DESC
```

**Natural Language Questions**:
- "Count employee work performance in the last 7 days"
- "Show ranking of pieces completed by each employee"

---

## 🎯 Usage Tips

### Asking Questions

**✅ Good Question Examples**:
```
1. "Query activity records for employee John Smith in the last 7 days"
2. "Count total pieces by department this month"
3. "Show all unfinished jobs for customer ABC"
4. "Query all related activities for tray T123"
5. "Count number by activity type"
```

**❌ Avoid These**:
```
1. "Query data" - Too vague
2. "Count" - Doesn't specify what to count
3. "Show me" - Not clear
```

### Field Naming Conventions

The system automatically understands these field relationships:

- Fields ending with `ID` are usually foreign keys
- `CustomerID` → Customers table
- `EmployeeID` → Employees table
- `JobID` → Jobs table
- `TrayID` → Trays table
- `DepartmentID` → Departments table
- `ActivityTypeID` → ActivityTypes table

### Date Queries

Common time ranges:
- "last 7 days" → `DATEADD(day, -7, GETDATE())`
- "this month" → `MONTH(DateTime) = MONTH(GETDATE())`
- "this year" → `YEAR(DateTime) = YEAR(GETDATE())`
- "yesterday" → `DATEDIFF(day, DateTime, GETDATE()) = 1`

---

## 🚀 System Optimizations

The enhanced SQL Agent includes:

1. ✅ Detailed documentation of all table relationships
2. ✅ Common query patterns
3. ✅ Field naming conventions
4. ✅ Best practices (using TOP, JOIN strategies, etc.)
5. ✅ Focus on core 7 business tables only

---

## 📞 API Endpoints

New endpoint:

```
GET /tables/relationships
```

Returns complete table relationship documentation.

---

## Test Recommendations

After starting the new API, try these questions:

```
1. "What core tables are in the database?"
2. "What is the relationship between Activities table and other tables?"
3. "Query the last 10 activity records with employee names"
4. "Count activities by department this month"
5. "Show all jobs and tray information for customer ABC"
```

The system now automatically understands table relationships and generates correct JOIN queries!



