import router from './index'
export default function(path, query, title){
	// 处理路径，移除.vue后缀
	let cleanPath = path.replace('.vue', '')
	
	// 构建路由路径
	let routePath = "/" + cleanPath
	
	// 动态添加路由（如果还不存在）
	try {
		router.addRoute({
			path: routePath,
			name: cleanPath,
			component: () => import("@/views/" + cleanPath + ".vue"),
		})
	} catch(e) {
		// 路由可能已经存在，继续执行
	}
	
	// 导航到目标路由
	router.push({path: routePath, query: query}).catch(err => {
		if (err.name !== 'NavigationDuplicated') {
			console.error('Navigation error:', err)
		}
	})
	
	// 设置页面标题
	if (title) {
		document.title = title
	}
}