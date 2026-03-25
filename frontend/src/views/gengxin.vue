<template>
  <div class="update-container">
    <div class="update-header">
      <h1>📊 数据更新中心</h1>
      <p>获取最新的股票数据，保持数据同步</p>
    </div>

    <!-- 股票列表更新区域 -->
    <div class="update-section">
      <h2>股票数据更新</h2>
      <div class="stock-update-list">
        <div 
          v-for="stock in stocks" 
          :key="stock.code"
          class="stock-update-item"
          :class="{'updating': stock.updating, 'completed': stock.completed}"
        >
          <div class="stock-info">
            <span class="stock-code">{{stock.code}}</span>
            <span class="stock-name">{{stock.name}}</span>
          </div>
          <div class="update-status">
            <span v-if="stock.updating" class="status-text">更新中...</span>
            <span v-else-if="stock.completed" class="status-text">✅ 已完成</span>
            <span v-else class="status-text">等待中</span>
            <button 
              @click="updateStock(stock)" 
              :disabled="stock.updating"
              class="update-btn"
            >
              {{stock.updating ? '更新中' : (stock.completed ? '重新更新' : '开始更新')}}
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 批量操作区域 -->
    <div class="batch-operations">
      <h2>批量操作</h2>
      <div class="batch-buttons">
        <button @click="updateAll" :disabled="isUpdatingAll" class="batch-btn primary">
          {{isUpdatingAll ? '正在更新所有数据...' : '更新所有股票数据'}}
        </button>
        <button @click="refreshMenu" class="batch-btn secondary">
          刷新股票菜单
        </button>
        <button @click="clearCache" class="batch-btn warning">
          清空缓存数据
        </button>
      </div>
    </div>

    <!-- 更新日志 -->
    <div class="update-log">
      <h2>更新日志</h2>
      <div class="log-container">
        <div v-for="(log, index) in updateLogs" :key="index" class="log-item">
          <span class="log-time">{{log.time}}</span>
          <span class="log-message">{{log.message}}</span>
          <span :class="'log-status ' + log.status">{{log.statusText}}</span>
        </div>
        <div v-if="updateLogs.length === 0" class="no-logs">
          暂无更新日志
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'DataUpdate',
  data() {
    return {
      stocks: [], // 改为空数组，动态加载
      isUpdatingAll: false,
      updateLogs: []
    }
  },
  methods: {
    async updateStock(stock) {
      stock.updating = true
      stock.completed = false
      
      this.addLog(`开始更新 ${stock.name}(${stock.code}) 数据`, 'info')
      
      try {
        // 调用后端API更新数据 - 这里使用loadstock功能
        let url = `http://localhost/com.myrequests!loadstock?stokcode=${stock.code}`
        await this.$axios.get(url)
        
        stock.completed = true
        this.addLog(`${stock.name}(${stock.code}) 数据更新完成`, 'success')
      } catch (error) {
        this.addLog(`${stock.name}(${stock.code}) 数据更新失败: ${error.message}`, 'error')
      } finally {
        stock.updating = false
      }
    },
    
    async updateAll() {
      this.isUpdatingAll = true
      this.addLog('开始批量更新所有股票数据', 'info')
      
      for (let stock of this.stocks) {
        if (!stock.updating) {
          await this.updateStock(stock)
          // 添加延迟避免请求过于频繁
          await new Promise(resolve => setTimeout(resolve, 1000))
        }
      }
      
      this.isUpdatingAll = false
      this.addLog('所有股票数据更新完成', 'success')
    },
    
    async refreshMenu() {
      try {
        this.addLog('刷新股票菜单数据', 'info')
        let url = 'http://localhost/com.stoksController!getmenus'
        let response = await this.$axios.get(url)

        const stockMenus = response.data || []
        // 更新stocks数组，包含所有从数据库获取的股票
        this.stocks = stockMenus.map(s => ({
          code: s.stokcode,
          name: s.stokname,
          updating: false,
          completed: false
        }))

        // 使用最新的菜单配置（去掉了股票数据和智能预测）
        const baseMenus = [
          { menuName: '🏠 首页', link: 'Home.vue', code: '', name: '首页' },
          { menuName: '🚀 高级图表', link: 'AdvancedCharts.vue', code: '', name: '高级图表分析' },
          { menuName: '➕ 添加股票', link: 'addMenu.vue', code: '', name: '添加股票' },
          { menuName: '🔄 数据更新', link: 'gengxin.vue', code: '', name: '数据更新' }
        ];
        this.$store.commit('setMenus', baseMenus)
        
        // 触发全局事件通知其他组件
        this.$root.$emit('menuRefreshed', stockMenus)
        
        this.addLog(`股票菜单刷新成功，共${stockMenus.length}个股票`, 'success')
      } catch (error) {
        this.addLog('股票菜单刷新失败: ' + error.message, 'error')
      }
    },
    
    clearCache() {
      this.addLog('清空缓存数据', 'warning')
      // 重置所有股票状态
      this.stocks.forEach(stock => {
        stock.updating = false
        stock.completed = false
      })
      // 清空日志
      setTimeout(() => {
        this.updateLogs = []
        this.addLog('缓存数据已清空', 'info')
      }, 1000)
    },
    
    // 初始化加载股票列表
    async loadInitialStocks() {
      try {
        let url = 'http://localhost/com.stoksController!getmenus'
        let response = await this.$axios.get(url)
        
        const stockMenus = response.data || []
        this.stocks = stockMenus.map(s => ({
          code: s.stokcode,
          name: s.stokname,
          updating: false,
          completed: false
        }))
        
        this.addLog(`加载了${stockMenus.length}个股票`, 'info')
      } catch (error) {
        console.error('加载股票列表失败:', error)
        this.addLog('加载股票列表失败: ' + error.message, 'error')
      }
    },
    
    addLog(message, status) {
      const statusText = {
        'info': '信息',
        'success': '成功', 
        'error': '错误',
        'warning': '警告'
      }[status] || '信息'
      
      this.updateLogs.unshift({
        time: new Date().toLocaleTimeString(),
        message,
        status,
        statusText
      })
      
      // 保持日志数量不超过50条
      if (this.updateLogs.length > 50) {
        this.updateLogs = this.updateLogs.slice(0, 50)
      }
    }
  },
  
  mounted() {
    document.title = '数据更新 - 股票预测系统'
    this.addLog('数据更新中心已加载', 'info')
    
    // 初始加载股票列表
    this.loadInitialStocks()
    
    // 监听菜单添加事件
    this.$root.$on('menuAdded', () => {
      console.log('gengxin: 收到menuAdded事件，刷新股票列表')
      this.refreshMenu()
    })
    
    this.$root.$on('menuRefreshed', () => {
      console.log('gengxin: 收到menuRefreshed事件，刷新股票列表')  
      this.loadInitialStocks()
    })
    
    this.$root.$on('menuDeleted', (deletedStock) => {
      console.log('gengxin: 收到menuDeleted事件，移除股票:', deletedStock)
      // 从股票列表中移除被删除的股票
      this.stocks = this.stocks.filter(stock => stock.code !== deletedStock.stokcode)
    })
  },
  
  beforeDestroy() {
    // 清理事件监听
    this.$root.$off('menuAdded')
    this.$root.$off('menuRefreshed')
    this.$root.$off('menuDeleted')
  }
}
</script>

<style scoped>
.update-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.update-header {
  text-align: center;
  margin-bottom: 40px;
  padding: 40px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 15px;
}

.update-header h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

.update-section, .batch-operations, .update-log {
  background: white;
  border-radius: 15px;
  padding: 30px;
  margin-bottom: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.1);
}

.update-section h2, .batch-operations h2, .update-log h2 {
  color: #333;
  margin-bottom: 20px;
  font-size: 1.5rem;
}

.stock-update-list {
  display: flex;
  flex-direction: column;
  gap: 15px;
}

.stock-update-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border: 2px solid #f0f2f5;
  border-radius: 10px;
  transition: all 0.3s ease;
}

.stock-update-item.updating {
  border-color: #ffa726;
  background: #fff8e1;
}

.stock-update-item.completed {
  border-color: #66bb6a;
  background: #f1f8e9;
}

.stock-info {
  display: flex;
  align-items: center;
  gap: 15px;
}

.stock-code {
  font-weight: bold;
  color: #667eea;
  font-size: 1.1rem;
}

.stock-name {
  color: #333;
}

.update-status {
  display: flex;
  align-items: center;
  gap: 15px;
}

.status-text {
  font-size: 0.9rem;
  color: #666;
}

.update-btn {
  background: #667eea;
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.3s ease;
}

.update-btn:hover:not(:disabled) {
  background: #5a67d8;
  transform: translateY(-2px);
}

.update-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.batch-buttons {
  display: flex;
  gap: 15px;
  flex-wrap: wrap;
}

.batch-btn {
  padding: 12px 24px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 1rem;
  transition: all 0.3s ease;
}

.batch-btn.primary {
  background: #667eea;
  color: white;
}

.batch-btn.secondary {
  background: #64b5f6;
  color: white;
}

.batch-btn.warning {
  background: #ffb74d;
  color: white;
}

.batch-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

.batch-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.log-container {
  max-height: 300px;
  overflow-y: auto;
  border: 1px solid #eee;
  border-radius: 8px;
  padding: 15px;
}

.log-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid #f5f5f5;
}

.log-time {
  color: #999;
  font-size: 0.9rem;
  min-width: 80px;
}

.log-message {
  flex: 1;
  margin: 0 15px;
  color: #333;
}

.log-status {
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 0.8rem;
  font-weight: bold;
}

.log-status.info {
  background: #e3f2fd;
  color: #1976d2;
}

.log-status.success {
  background: #e8f5e8;
  color: #388e3c;
}

.log-status.error {
  background: #ffebee;
  color: #d32f2f;
}

.log-status.warning {
  background: #fff3e0;
  color: #f57c00;
}

.no-logs {
  text-align: center;
  color: #999;
  padding: 20px;
}

@media (max-width: 768px) {
  .update-header h1 {
    font-size: 2rem;
  }
  
  .stock-update-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 15px;
  }
  
  .batch-buttons {
    flex-direction: column;
  }
  
  .log-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
}
</style>
