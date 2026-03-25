<template>
	<div id="app">
		     <nav class="navbar">
		         <div class="logo">
		             <img style="border-radius: 15px 30px;" src="https://copyright.bdstatic.com/vcg/creative/a7ea374e248624a2f41406c5df7e019e.eps@h_1280" alt="公司Logo"> <!-- 替换为你的logo图片路径 -->
		         </div>
		         <ul class="links">
					 <li><a @click="goToHome" style="cursor: pointer;">股票预测系统</a></li>
					 
					 <!-- 模式切换按钮 -->
					 <li class="mode-toggle">
						 <button @click="toggleMode" :class="['mode-btn', {active: isAddMode}]">
							 {{isAddMode ? '➕ 添加模式' : '🗑️ 删除模式'}}
						 </button>
					 </li>
					 
					 <!-- 添加按钮（仅在添加模式显示） -->
					 <li v-if="isAddMode">
						 <a @click="addMenu">➕ 添加股票</a>
					 </li>
					 
		             <!-- 股票列表 -->
					 <li v-for="menu in menus" :key="menu.stokcode" class="stock-item">
						 <div class="stock-container">
							 <a @click="loadallstoks(menu.stokcode,menu.stokname)" class="stock-name">
								 {{menu.stokname}}
							 </a>
							 <!-- 删除按钮（仅在删除模式显示） -->
							 <button v-if="!isAddMode" @click="deleteStock(menu.stokcode, menu.stokname)" 
									 class="delete-btn" title="删除股票">
								 ❌
							 </button>
						 </div>
					 </li>
		         </ul>
				 <div class="avatar">
					 <img src="https://gips1.baidu.com/it/u=3060891652,1373261891&fm=3074&app=3074&f=JPEG" alt="用户头像"> <!-- 替换为你的头像图片路径 -->
				 </div>
			 </nav>
	</div>
</template>


<script>
import routerSupport from '@/router/routerSupport'

export default {
  data(){
	  return {
		  menus:[],
		  refreshInterval: null,
		  isAddMode: true // true: 添加模式, false: 删除模式
	  }
  },
  methods:{
	  // 跳转到首页
	  goToHome(){
		  routerSupport.call(this, 'Home.vue', {}, '首页 - 股票预测系统')
	  },
	  //code 股票代码
	  //name股票名称   
	  loadallstoks(code,name){
		  // 不再覆盖菜单，保持完整菜单显示
		  // 直接跳转到股票页面
		  routerSupport.call(this, "showstoks.vue", {stokcode:code}, name)
	  },
	  addMenu(){
		  routerSupport.call(this, "addMenu.vue", {}, "添加菜单")
	  },
	  
	  // 切换添加/删除模式
	  toggleMode(){
		  this.isAddMode = !this.isAddMode
		  console.log('切换模式:', this.isAddMode ? '添加模式' : '删除模式')
	  },
	  
	  // 删除股票
	  async deleteStock(stokcode, stokname) {
		  // 确认删除
		  if (!confirm(`确定要删除股票 "${stokname}" (${stokcode}) 吗？\n\n⚠️ 删除后将无法恢复！`)) {
			  return
		  }
		  
		  try {
			  const url = `http://localhost/com.stoksController!deletemenu?stokcode=${stokcode}`
			  const response = await this.$axios.get(url)
			  
			  if (response.data.success || response.data.deleted) {
				  alert(`✅ 成功删除股票 "${stokname}" (${stokcode})`)
				  
				  // 刷新菜单列表
				  this.refreshMenus()
				  
				  // 通知其他组件更新
				  this.$root.$emit('menuDeleted', {stokcode, stokname})
				  this.$root.$emit('menuRefreshed')
			  } else {
				  alert(`❌ 删除失败: ${response.data.error || '未知错误'}`)
			  }
		  } catch (error) {
			  console.error('删除股票失败:', error)
			  alert('❌ 删除失败，请检查网络连接或稍后重试！')
		  }
	  },
	  
	  // 刷新菜单数据
	  async refreshMenus() {
		 try {
			 let url = "http://localhost/com.stoksController!getmenus"
			 const response = await this.$axios.get(url)
			 this.menus = response.data || []
		 } catch (error) {
			 console.error('刷新菜单失败:', error)
		 }
	  }
  },
  mounted() {
	 // 初始加载菜单
	 this.refreshMenus()
	 
	 // 设置定时刷新（每30秒检查一次新菜单）
	 this.refreshInterval = setInterval(() => {
		 this.refreshMenus()
	 }, 30000)
	 
	 // 监听全局事件
	 // 监听菜单添加和更新事件
	 this.$root.$on('menuAdded', () => {
		 console.log('Navbar收到menuAdded事件')
		 this.refreshMenus()
	 })
	 
	 this.$root.$on('menuRefreshed', () => {
		 console.log('Navbar收到menuRefreshed事件') 
		 this.refreshMenus()
	 })
  },
  
  beforeDestroy() {
	 // 清除定时器
	 if (this.refreshInterval) {
		 clearInterval(this.refreshInterval)
	 }
	 // 移除事件监听
	 this.$root.$off('menuAdded')
	 this.$root.$off('menuRefreshed')
  }
}
</script>
<style>
	.test .test2{
		width: 100px;
		height: 100px;
		background-color: gray;
	}
	.test{
		width: 200px;
		height: 200px;
		background-color: red;
	}
	body {
		margin: 0;
		font-family: Arial, sans-serif;
	}
	.navbar {
		display: flex;
		justify-content: space-between;
		align-items: center;
		background-color: #333;
		padding: 10px 20px;
	}
	.navbar .logo img {
		height: 60px; /* 根据需要调整logo大小 */
	}
	.navbar .links {
		display: flex;
		list-style-type: none;
	}
	.navbar .links li {
		margin: 0 15px;
	}
	.navbar .avatar img {
		border-radius: 50%; /* 使头像图片变为圆形 */
		width: 60px; /* 设置与高度相同的宽度以确保图片是正方形 */
		height: 60px; /* 高度设置为自动以保持图片的纵横比，但由于宽度和高度相同，这里其实不需要 */
		object-fit: cover; /* 确保图片在保持纵横比的情况下填充整个容器 */
		
	}
	.navbar .links a {
		color: white;
		text-decoration: none;
		padding: 10px 15px;
		display: block;
		transition: background-color 0.3s;
	}
	.navbar .links a:hover {
		background-color: #575757;
		border-radius: 5px;
	}
	
	/* 模式切换按钮样式 */
	.mode-toggle {
		margin: 0 20px;
	}
	
	.mode-btn {
		background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
		color: white;
		border: none;
		padding: 8px 16px;
		border-radius: 20px;
		cursor: pointer;
		font-size: 14px;
		transition: all 0.3s ease;
		box-shadow: 0 2px 8px rgba(0,0,0,0.2);
	}
	
	.mode-btn:hover {
		background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
		transform: translateY(-2px);
		box-shadow: 0 4px 12px rgba(0,0,0,0.3);
	}
	
	.mode-btn.active {
		background: linear-gradient(135deg, #00b894 0%, #00a085 100%);
	}
	
	/* 股票项容器 */
	.stock-item {
		position: relative;
	}
	
	.stock-container {
		display: flex;
		align-items: center;
		gap: 8px;
	}
	
	.stock-name {
		color: white;
		text-decoration: none;
		padding: 10px 15px;
		display: block;
		transition: background-color 0.3s;
	}
	
	.stock-name:hover {
		background-color: #575757;
		border-radius: 5px;
	}
	
	/* 删除按钮样式 */
	.delete-btn {
		background: linear-gradient(135deg, #ff6b6b 0%, #ee5a52 100%);
		color: white;
		border: none;
		padding: 6px 8px;
		border-radius: 50%;
		cursor: pointer;
		font-size: 12px;
		transition: all 0.3s ease;
		min-width: 28px;
		height: 28px;
		display: flex;
		align-items: center;
		justify-content: center;
	}
	
	.delete-btn:hover {
		background: linear-gradient(135deg, #ff5252 0%, #d32f2f 100%);
		transform: scale(1.1);
		box-shadow: 0 2px 8px rgba(255,107,107,0.4);
	}
	
</style>