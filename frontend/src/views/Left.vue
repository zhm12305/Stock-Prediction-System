<template>
	<div class="container">
	    <aside class="sidebar">
	        <!-- 基础功能菜单 -->
	        <div class="menu-section">
	            <h3 class="menu-title">🏠 系统功能</h3>
	            <ul class="menu-list">
	                <li v-for="menu in baseMenus" :key="menu.menuName" class="menu-item">
	                    <a @click="toPage(menu.link,menu.code,menu.name)" class="menu-link">
	                        {{menu.menuName}}
	                    </a>
	                </li>
	            </ul>
	        </div>
	        
	        <!-- 股票菜单 -->
	        <div class="menu-section" v-if="stockMenus.length > 0">
	            <h3 class="menu-title">📈 我的股票</h3>
	            <ul class="menu-list">
	                <li v-for="stock in stockMenus" :key="stock.stokcode" class="menu-item stock-item">
	                    <a @click="loadStockPage(stock.stokcode, stock.stokname)" class="menu-link stock-link">
	                        <span class="stock-code">{{stock.stokcode}}</span>
	                        <span class="stock-name">{{stock.stokname}}</span>
	                    </a>
	                </li>
	            </ul>
	        </div>
	    </aside>
	</div>
</template>

<script>
import routerSupport from '@/router/routerSupport'

export default{
	data() {
		return {
			stockMenus: []
		}
	},
	computed: {
		baseMenus() {
			return this.$store.getters.getMenus || []
		}
	},
	methods:{
		toPage(link, code, name){
			// 使用routerSupport进行路由跳转
			let query = code ? {code: code, name: name} : {}
			routerSupport.call(this, link, query, name)
		},
		
		loadStockPage(code, name){
			// 和顶部菜单栏一样的效果：直接跳转到股票详情页
			// 不再设置子菜单，保持完整菜单显示
			routerSupport.call(this, "showstoks.vue", {stokcode: code}, name)
		},
		
		async loadStockMenus() {
			try {
				const url = "http://localhost/com.stoksController!getmenus"
				const response = await this.$axios.get(url)
				this.stockMenus = response.data || []
			} catch (error) {
				console.error('加载股票菜单失败:', error)
				this.stockMenus = []
			}
		}
	},
	
	mounted() {
		// 初始加载股票菜单
		this.loadStockMenus()
		
		// 监听菜单更新事件
		this.$root.$on('menuAdded', () => {
			this.loadStockMenus()
		})
		
    this.$root.$on('menuRefreshed', (stockMenus) => {
      this.stockMenus = stockMenus || []
    })
    
    this.$root.$on('menuDeleted', (deletedStock) => {
      console.log('Left: 收到menuDeleted事件，移除股票:', deletedStock)
      // 从股票菜单中移除被删除的股票
      this.stockMenus = this.stockMenus.filter(stock => stock.stokcode !== deletedStock.stokcode)
    })
		
		// 定时刷新股票菜单
		this.refreshInterval = setInterval(() => {
			this.loadStockMenus()
		}, 60000) // 每分钟刷新一次
	},
	
  beforeDestroy() {
    if (this.refreshInterval) {
      clearInterval(this.refreshInterval)
    }
    this.$root.$off('menuAdded')
    this.$root.$off('menuRefreshed')
    this.$root.$off('menuDeleted')
  }
}
</script>


<style scoped>
.container {
    display: flex;
    flex-wrap: nowrap;
    min-height: 100vh;
}

.sidebar {
    background: linear-gradient(180deg, #2c3e50 0%, #34495e 100%);
    width: 220px;
    padding: 0;
    box-shadow: 3px 0 15px rgba(0,0,0,0.2);
    color: white;
    overflow-y: auto;
    max-height: 100vh;
}

/* 菜单区域 */
.menu-section {
    margin-bottom: 25px;
}

.menu-title {
    margin: 0;
    padding: 15px 20px 10px 20px;
    font-size: 0.9rem;
    font-weight: 600;
    color: #bdc3c7;
    text-transform: uppercase;
    letter-spacing: 1px;
    border-bottom: 1px solid #3d4f5f;
    background: rgba(255,255,255,0.05);
}

.menu-list {
    list-style-type: none;
    padding: 0;
    margin: 0;
}

.menu-item {
    border-bottom: 1px solid rgba(255,255,255,0.1);
}

.menu-link {
    text-decoration: none;
    color: #ecf0f1;
    display: block;
    padding: 12px 20px;
    transition: all 0.3s ease;
    cursor: pointer;
    font-size: 0.9rem;
    position: relative;
}

.menu-link:hover {
    background: linear-gradient(90deg, rgba(52, 152, 219, 0.2), rgba(155, 89, 182, 0.2));
    color: white;
    transform: translateX(3px);
    border-left: 3px solid #3498db;
}

.menu-link:active {
    background: linear-gradient(90deg, rgba(52, 152, 219, 0.4), rgba(155, 89, 182, 0.4));
}

/* 股票菜单特殊样式 */
.stock-item {
    border-left: 3px solid transparent;
    transition: border-left 0.3s ease;
}

.stock-item:hover {
    border-left: 3px solid #e74c3c;
}

.stock-link {
    display: flex;
    flex-direction: column;
    padding: 10px 20px;
    line-height: 1.3;
}

.stock-link:hover {
    background: linear-gradient(90deg, rgba(231, 76, 60, 0.2), rgba(230, 126, 34, 0.2));
    border-left: none;
    transform: translateX(0);
}

.stock-code {
    font-size: 0.8rem;
    color: #95a5a6;
    font-weight: 600;
    margin-bottom: 2px;
}

.stock-name {
    font-size: 0.9rem;
    color: #ecf0f1;
    font-weight: 500;
}

/* 响应式设计 */
@media (max-width: 768px) {
    .sidebar {
        width: 180px;
    }
    
    .menu-title {
        font-size: 0.8rem;
        padding: 12px 15px 8px 15px;
    }
    
    .menu-link {
        padding: 10px 15px;
        font-size: 0.8rem;
    }
    
    .stock-link {
        padding: 8px 15px;
    }
}

/* 滚动条样式 */
.sidebar::-webkit-scrollbar {
    width: 6px;
}

.sidebar::-webkit-scrollbar-track {
    background: rgba(255,255,255,0.1);
}

.sidebar::-webkit-scrollbar-thumb {
    background: rgba(255,255,255,0.3);
    border-radius: 3px;
}

.sidebar::-webkit-scrollbar-thumb:hover {
    background: rgba(255,255,255,0.5);
}
</style>