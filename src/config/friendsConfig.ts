import type { FriendLink, FriendsPageConfig } from "../types/friendsConfig";

// 可以在src/content/spec/friends.md中编写友链页面下方的自定义内容

// 友链页面配置
export const friendsPageConfig: FriendsPageConfig = {
	// 页面标题，如果留空则使用 i18n 中的翻译
	title: "",

	// 页面描述文本，如果留空则使用 i18n 中的翻译
	description: "",

	// 是否显示底部自定义内容（friends.mdx 中的内容）
	showCustomContent: true,

	// 是否显示评论区，需要先在commentConfig.ts启用评论系统
	showComment: true,

	// 是否开启随机排序配置，如果开启，就会忽略权重，构建时进行一次随机排序
	randomizeSort: true,
};

// 友链配置
export const friendsConfig: FriendLink[] = [
	{
		title: "CoderMBTI",
		imgurl: "https://halfcooler.github.io/CoderMbti.NET/icon-192.png",
		desc: "来测测你的代码人格类型吧！",
		siteurl: "https://halfcooler.github.io/CoderMbti.NET",
		tags: ["Tool"],
		weight: 1,
		enabled: true,
	},
	{
		title: "HitszCsReexam",
		imgurl: "https://www.hit.edu.cn/_upload/article/images/d3/ec/8fcaa5d24cb59a8e9660324ef50b/735df70a-538b-4bd6-8e52-3f373085a616.png",
		desc: "计科复试机考复习和模拟",
		siteurl: "https://halfcooler.github.io/HitszCsReexam",
		tags: ["Tool"],
		weight: 1,
		enabled: true,
	},
	{
		title: "Firefly Docs",
		imgurl: "https://docs-firefly.cuteleaf.cn/logo.png",
		desc: "Firefly主题模板文档",
		siteurl: "https://docs-firefly.cuteleaf.cn",
		tags: ["Docs"],
		weight: 0,
		enabled: true,
	},
	{
		title: "学文の小站",
		imgurl: "https://avatars.githubusercontent.com/u/157806748?v=4",
		desc: "学文の小站",
		siteurl: "https://xw-soleil.github.io/",
		tags: ["Blog"],
		weight: 0,
		enabled: true,
	},
	{
		title: "W.D. Gaster（维度之王）",
		imgurl: "https://avatars.githubusercontent.com/u/182055930?v=4",
		desc: "W.D. Gaster 703 的个人博客",
		siteurl: "https://wdgaster703.github.io/",
		tags: ["Blog"],
		weight: 0,
		enabled: true,
	}
];

// 获取启用的友链并进行排序
export const getEnabledFriends = (): FriendLink[] => {
	const friends = friendsConfig.filter((friend) => friend.enabled);

	if (friendsPageConfig.randomizeSort) {
		return friends.sort(() => Math.random() - 0.5);
	}

	return friends.sort((a, b) => b.weight - a.weight);
};
