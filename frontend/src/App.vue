<template>
  <div id="app">
	  
	  <navbar msg2="AAA"></navbar>
	  <div class="container">
	    <div class="left">
			<leftnavbar></leftnavbar>
		</div>
	    <div class="right" style="width: 100%;">
			<router-view :key="$route.fullPath"/>
		</div>
	  </div>
	  
	   
  
  </div>
</template>

<script>
	export default {
	   data(){
			return {
				user:{id:1}
			}
	   },
   created() {
       // 初始化菜单数据
       this.initializeMenus()
   },
   methods:{
	   test(){
		 this.$axios.get("http://localhost/test")
		 .then(response => {
			 this.user = response.data
		 })
	   },
	   initializeMenus(){
		   // 初始化左侧菜单数据 - 分类组织
		   const menus = [
			   // 基础功能
			   { menuName: '🏠 首页', link: 'Home.vue', code: '', name: '首页', category: 'basic' },
			   { menuName: '🚀 高级图表', link: 'AdvancedCharts.vue', code: '', name: '高级图表分析', category: 'basic' },
			   { menuName: '➕ 添加股票', link: 'addMenu.vue', code: '', name: '添加股票', category: 'basic' },
			   { menuName: '🔄 数据更新', link: 'gengxin.vue', code: '', name: '数据更新', category: 'basic' },
			   
			   // 机器学习核心功能
			   { menuName: '🔬 模型实验室', link: 'ModelLab.vue', code: '', name: '机器学习模型实验室', category: 'ml_core' },
			   { menuName: '📊 技术指标工作室', link: 'TechnicalIndicators.vue', code: '', name: '技术指标分析工作室', category: 'ml_core' },
			   { menuName: '📈 交易信号生成器', link: 'TradingSignals.vue', code: '', name: '智能交易信号生成器', category: 'ml_core' }
			   
			   // 高级分析功能 (已隐藏)
			   // { menuName: '⚠️ 智能风险评估', link: 'RiskAnalysis.vue', code: '', name: '风险评估分析', category: 'advanced' },
			   // { menuName: '💼 投资组合优化', link: 'PortfolioOptimizer.vue', code: '', name: '智能投资组合', category: 'advanced' },
			   // { menuName: '⏱️ 策略回测中心', link: 'BacktestCenter.vue', code: '', name: '策略回测中心', category: 'advanced' },
			   
			   // 实时监控功能 (已隐藏)
			   // { menuName: '🚨 实时预警系统', link: 'AlertSystem.vue', code: '', name: '实时预警系统', category: 'realtime' },
			   // { menuName: '📝 AI分析师', link: 'AIAnalyst.vue', code: '', name: 'AI智能分析师', category: 'realtime' },
			   // { menuName: '💭 市场情绪分析', link: 'SentimentAnalysis.vue', code: '', name: '市场情绪分析', category: 'realtime' }
		   ];
		   this.$store.commit('setMenus', menus);
	   }
   },
	   components:{
		   navbar: () => import('./views/Navbar.vue'),
		   leftnavbar: () => import('./views/Left.vue')
	   }
	}
</script>


<style>
	body {
		margin: 0;
		font-family: Arial, sans-serif;
		background-color: #F0F2F5;
	}
	.navbar {
		display: flex;
		justify-content: space-between;
		align-items: center;
		background-color: #333;
		padding: 10px 20px;
		position: fixed;
		top: 0;
		left: 0;
		right: 0;
		z-index: 1000;
		box-shadow: 0 2px 4px rgba(0,0,0,0.1);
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
	
	.container {
	  margin-top: 80px; /* 为固定的navbar预留空间 */
	  display: flex; /* 改用flex布局更简单 */
	}
	.left {
	  position: fixed;
	  top: 34px; /* 精确调整到navbar下方，避免空隙 */
	  left: 0;
	  width: 220px;
	  height: calc(100vh - 42px);
	  overflow-y: auto;
	  z-index: 999;
	  box-sizing: border-box;
	}
	
	.right {
	  margin-left: 220px; /* 为固定左侧菜单留出空间 */
	  box-sizing: border-box;
	  padding: 20px;
	  min-height: calc(100vh - 80px);
	  width: calc(100vw - 220px); /* 使用视口宽度计算 */
	}
</style>