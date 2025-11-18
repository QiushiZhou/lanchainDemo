# LangSmith Quick Start Guide (中文版)

## 🎯 5 分钟快速开始

---

## 第一步：注册 LangSmith

### 1. 访问官网

打开浏览器访问：**https://smith.langchain.com/**

### 2. 注册账号

- 点击 **"Sign Up"**
- 可以用 GitHub 账号或邮箱注册
- 免费套餐每月包含：
  - ✅ 5,000 traces（追踪记录）
  - ✅ 基础功能
  - ✅ 7 天数据保留

### 3. 创建 API Key

注册后：
1. 点击左下角 **Settings** ⚙️
2. 选择 **API Keys**
3. 点击 **Create API Key**
4. 给 Key 起个名字，比如 "SQL Chatbot"
5. **复制 API Key**（只显示一次，记得保存！）

格式类似：`ls_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx`

---

## 第二步：配置你的项目

### 1. 找到你的 `.env` 文件

在项目目录：`C:\Users\jzhou\Downloads\testCursor\lanchainDemo\.env`

### 2. 添加 LangSmith 配置

在 `.env` 文件末尾添加：

```env
# ============================================
# LangSmith Configuration (监控和调试)
# ============================================

# 启用追踪
LANGCHAIN_TRACING_V2=true

# 你的 LangSmith API Key（替换下面的内容）
LANGCHAIN_API_KEY=ls_your_actual_api_key_here

# 项目名称（可以自定义）
LANGCHAIN_PROJECT=sql-chatbot
```

**示例**（实际使用时替换 API Key）：
```env
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls_abc123def456ghi789jkl012mno345pqr678stu901vwx234yz
LANGCHAIN_PROJECT=sql-chatbot
```

### 3. 保存文件

按 `Ctrl + S` 保存 `.env` 文件

---

## 第三步：安装依赖

### 打开 PowerShell

在项目目录运行：

```powershell
cd C:\Users\jzhou\Downloads\testCursor\lanchainDemo
pip install langsmith
```

或者重新安装所有依赖：

```powershell
pip install -r requirements.txt
```

---

## 第四步：重启 API 服务

### 1. 停止当前运行的 API

如果 API 正在运行，按 `Ctrl + C` 停止

### 2. 重新启动

```powershell
python api_server.py
```

### 3. 确认启用成功

你应该看到：

```
🔍 LangSmith tracing enabled - Project: sql-chatbot
   View traces at: https://smith.langchain.com/
```

如果看到这个，说明配置成功！✅

---

## 第五步：测试并查看追踪

### 1. 使用 Streamlit 提问

启动 Streamlit（如果还没启动）：

```powershell
python -m streamlit run streamlit_app.py
```

### 2. 提一个问题

例如：
```
"What is Mike Ramey employee id?"
```

或者：
```
"Show the last 10 activities with employee names"
```

### 3. 查看 LangSmith 追踪

1. 打开浏览器访问：**https://smith.langchain.com/**
2. 登录你的账号
3. 点击左侧 **Projects**
4. 选择 **sql-chatbot** 项目
5. 你会看到刚才的查询！

---

## 📊 LangSmith 界面导览

### 主界面 - Projects

```
┌─────────────────────────────────────────┐
│ Projects                                │
├─────────────────────────────────────────┤
│ 📁 sql-chatbot                          │
│    5 runs today                         │
│    Last run: 2 minutes ago              │
└─────────────────────────────────────────┘
```

点击项目名称进入详情。

### 追踪列表

```
┌──────────────────────────────────────────────────┐
│ Run Name                 Status  Duration  Time  │
├──────────────────────────────────────────────────┤
│ 🤖 SQL Chat Agent       ✅ Success  2.3s   Now   │
│ 🤖 SQL Chat Agent       ✅ Success  1.8s   2m ago│
│ 🤖 SQL Chat Agent       ❌ Error    0.5s   5m ago│
└──────────────────────────────────────────────────┘
```

点击任意一行查看详细追踪。

### 追踪详情（最重要！）

点击一个追踪后，你会看到：

#### 1. 概览信息

```
SQL Chat Agent
Status: ✅ Success
Duration: 2.34s
Start: 2024-01-15 10:30:45
Model: gpt-4
```

#### 2. 运行树（Run Tree）

```
📊 SQL Chat Agent (2.34s)
├─ 🤖 ChatOpenAI (0.45s)
│  ├─ Input: System prompt + user question
│  ├─ Output: Tool call decision
│  └─ 💰 Tokens: 450 input, 50 output
│
├─ 🔧 sql_db_list_tables (0.31s)
│  ├─ Action: List available tables
│  └─ Output: Activities, Employees, Jobs...
│
├─ 🔧 sql_db_schema (0.28s)
│  ├─ Input: Activities, Employees
│  └─ Output: [Table structure details]
│
├─ 🤖 ChatOpenAI (0.52s)
│  ├─ Input: Schema + user question
│  ├─ Output: SQL query
│  └─ 💰 Tokens: 890 input, 120 output
│
├─ 🔧 sql_db_query (0.65s)
│  ├─ SQL: SELECT TOP 10 a.ActivityID...
│  └─ Output: [Query results - 10 rows]
│
└─ 🤖 ChatOpenAI (0.13s)
   ├─ Input: Query results
   ├─ Output: Final answer
   └─ 💰 Tokens: 200 input, 150 output
```

#### 3. 详细步骤

点击运行树中的任意步骤，右侧会显示：

- **Input**：输入的完整内容
- **Output**：输出的完整内容
- **Metadata**：元数据（时间、token 等）
- **Error**：如果有错误会显示

#### 4. 时间线视图（Timeline）

```
0s        0.5s      1.0s      1.5s      2.0s      2.5s
├─────────┼─────────┼─────────┼─────────┼─────────┤
│ LLM Call│         │         │         │         │
│         │Tool Call│         │         │         │
│         │         │Tool Call│         │         │
│         │         │         │ LLM Call│         │
│         │         │         │         │Tool Call│
```

---

## 🎓 实际使用示例

### 例子 1：查看 SQL 查询

**场景**：用户问 "Show employee activities"，但结果不对

**步骤**：
1. 在 LangSmith 找到这个查询
2. 展开运行树
3. 找到 `sql_db_query` 步骤
4. 查看生成的 SQL：

```sql
SELECT 
    e.FirstName + ' ' + e.LastName AS EmployeeName,
    a.DateTime,
    a.Pieces
FROM Activities a
LEFT JOIN Employees e ON a.EmployeeID = e.EmployeeID
-- 啊哈！发现问题了
WHERE a.DateTime > '2024-01-01'  -- 这个条件不对！
```

5. 现在你知道问题在哪了！

### 例子 2：性能优化

**场景**：某些查询很慢

**步骤**：
1. 在追踪列表中，点击 **Duration** 排序
2. 找到最慢的查询
3. 查看运行树，找到最慢的步骤
4. 可能发现：

```
🔧 sql_db_query (8.5s)  ← 这步太慢了！
   SQL: SELECT * FROM Activities  ← 没有限制条件！
        ORDER BY DateTime DESC
```

5. 优化：加上 `TOP 100` 限制

### 例子 3：错误调试

**场景**：查询失败

**步骤**：
1. 找到失败的追踪（红色 ❌）
2. 展开运行树
3. 找到错误的步骤
4. 查看错误信息：

```
❌ sql_db_query
   Error: Invalid column name 'EmploeeID'
   SQL: SELECT * FROM Activities WHERE EmploeeID = 1
```

5. 发现拼写错误：应该是 `EmployeeID`

---

## 🔥 高级功能

### 1. 搜索和过滤

在追踪列表页面：

```
🔍 Search: [employee]        ← 搜索包含 "employee" 的查询
📅 Date: [Last 7 days ▼]     ← 选择时间范围
✅ Status: [All ▼]           ← 按成功/失败过滤
⏱️ Duration: [> 2s]          ← 只看慢查询
```

### 2. 对比追踪

选择多个追踪，点击 **Compare**：

```
查询 A              vs              查询 B
Duration: 2.3s                     Duration: 4.1s
Tokens: 1500                       Tokens: 2200
Status: Success                    Status: Success

差异：
- 查询 B 多了一个 JOIN
- 查询 B 的 sql_db_query 慢了 1.5s
```

### 3. 添加反馈

在追踪详情页：

```
👍 Thumbs up / 👎 Thumbs down
💬 Add comment: "这个查询生成的 SQL 很完美！"
🏷️ Add tags: [good-example, production]
```

### 4. 导出数据

点击 **Export** 可以导出：
- JSON 格式的完整追踪
- CSV 格式的汇总数据

---

## 📊 Dashboard 和统计

### 查看统计

点击左侧 **Dashboard**：

```
📈 Today's Overview
─────────────────────
Total Runs: 45
Success Rate: 95.6%
Avg Duration: 2.1s
Total Tokens: 67,500
Estimated Cost: $0.42

📊 Charts
─────────
[查询量趋势图]
[成功率图表]
[延迟分布]
[Token 使用量]
```

### 分析图表

- **Runs over time**: 查看查询量趋势
- **Success rate**: 监控成功率
- **Latency**: 性能分析
- **Cost**: 费用追踪

---

## 💡 最佳实践

### 1. 开发阶段

```env
# 开发时启用追踪
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=sql-chatbot-dev
```

追踪所有查询，用于：
- 🐛 调试问题
- 📚 学习 Agent 行为
- ⚡ 优化性能

### 2. 生产环境

```env
# 生产环境采样追踪
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=sql-chatbot-prod
LANGCHAIN_TRACING_SAMPLING_RATE=0.1  # 只追踪 10%
```

### 3. 按功能分项目

```env
# 不同功能用不同项目
LANGCHAIN_PROJECT=sql-chatbot-analytics  # 分析查询
LANGCHAIN_PROJECT=sql-chatbot-reports    # 报表查询
```

---

## 🆘 常见问题

### Q1: 追踪没有出现？

**检查清单**：
- [ ] `.env` 中 `LANGCHAIN_TRACING_V2=true`？
- [ ] API Key 正确？
- [ ] 重启了 API 服务？
- [ ] 等待 5-10 秒（追踪有延迟）
- [ ] 刷新 LangSmith 页面

### Q2: API Key 无效？

**解决方法**：
1. 检查 `.env` 中没有多余空格
2. 确认 Key 以 `ls_` 开头
3. 在 LangSmith 重新生成 Key
4. 重启 API 服务

### Q3: 追踪太多，看不过来？

**解决方法**：
1. 使用搜索和过滤
2. 按时间范围查看
3. 只追踪生产环境的 10%（sampling）
4. 使用多个项目分类

### Q4: 数据隐私问题？

**注意**：
- LangSmith 会存储你的查询和结果
- 包括 SQL 查询和返回的数据
- 如果数据敏感，考虑：
  - 只在开发环境使用
  - 使用采样（只追踪部分查询）
  - 升级到企业版（本地部署）

---

## 📱 移动端访问

LangSmith 网页适配移动端：
- 手机浏览器访问 https://smith.langchain.com/
- 随时随地查看追踪
- 接收错误通知

---

## 🎓 学习资源

### 官方资源
- 📚 **文档**：https://docs.smith.langchain.com/
- 🎥 **视频教程**：YouTube 搜索 "LangSmith tutorial"
- 💬 **社区**：https://github.com/langchain-ai/langchain/discussions

### 推荐阅读
1. **LangSmith 入门指南**
2. **调试 LLM 应用最佳实践**
3. **性能优化技巧**

---

## ✅ 完成检查清单

完成以下步骤，你就可以开始用 LangSmith 了：

- [ ] ✅ 在 smith.langchain.com 注册
- [ ] ✅ 获取 API Key
- [ ] ✅ 添加到 `.env` 文件
- [ ] ✅ 安装 `langsmith` 包
- [ ] ✅ 重启 API 服务
- [ ] ✅ 看到 "LangSmith tracing enabled" 消息
- [ ] ✅ 提一个测试问题
- [ ] ✅ 在 LangSmith 看到追踪记录
- [ ] ✅ 探索运行树和详细信息

---

## 🎉 开始使用！

现在你已经知道如何使用 LangSmith 了！

**下一步**：
1. 配置你的 `.env` 文件
2. 重启 API 服务
3. 提几个问题
4. 在 LangSmith 中探索追踪

**记住**：LangSmith 是你的 AI 应用"显微镜"，帮你看清每一个细节！🔍✨

有问题随时查看这个文档，或访问 LangSmith 官方文档。

Happy Debugging! 🚀



