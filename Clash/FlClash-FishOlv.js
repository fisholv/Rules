const main = (config) => {
  const categories = [
    "GitHub", "AI-CN", "AI", "AppleCN", "Apple",
    "Meta", "Microsoft", "X", "Telegram", "PayPal", "PikPak",
    "Steam", "Game", "BiliBili", "Netflix", "Disney",
    "TikTok", "Spotify", "YouTube", "Google",
    "ChinaDomain", "ChinaIP"
  ];

  const directFirst = new Set([
    "AI-CN", "AppleCN", "Microsoft", "PayPal",
    "Steam", "BiliBili", "ChinaDomain", "ChinaIP"
  ]);

  // Qure Color 策略组图标
  const iconBase = "https://raw.githubusercontent.com/Koolson/Qure/master/IconSet/Color/";
  const icons = {
    PROXY: "Proxy",
    GitHub: "GitHub_1",
    "AI-CN": "Final_1",
    AI: "Final",
    AppleCN: "https://raw.githubusercontent.com/lige47/lige_icon/main/icon/03CNSoft/apple.png",
    Apple: "Apple",
    Meta: "Facebook",
    Microsoft: "Microsoft",
    X: "https://raw.githubusercontent.com/lige47/lige_icon/main/icon/04ProxySoft/twitter(2).png",
    Telegram: "Telegram",
    PayPal: "PayPal",
    PikPak: "https://raw.githubusercontent.com/lige47/lige_icon/main/icon/03CNSoft/pikpak.png",
    Steam: "Steam",
    Game: "Game",
    BiliBili: "bilibili_4",
    Netflix: "Netflix",
    Disney: "Disney+",
    TikTok: "TikTok_2",
    Spotify: "Spotify",
    YouTube: "YouTube",
    Google: "Google_Search",
    ChinaDomain: "China",
    ChinaIP: "China_Map"
  };

  const icon = name => icons[name].startsWith("https://")
    ? icons[name]
    : iconBase + icons[name] + ".png";

  const base = "https://raw.githubusercontent.com/fisholv/Rules/main/Clash/Rules";
  const nodes = config.proxies;

  if (!Array.isArray(nodes) || !nodes.length) {
    throw new Error("订阅中没有 proxies 节点");
  }

  // 避免节点名与自定义策略组或内置策略冲突
  const used = new Set([
    "PROXY", "DIRECT", "REJECT", "REJECT-DROP",
    "PASS", "COMPATIBLE", "GLOBAL", ...categories
  ]);
  const renamed = new Map();
  config.proxies = nodes.map((node) => {
    const original = node.name;
    let name = original;
    let n = 1;
    while (used.has(name)) {
      name = original + " (Node " + n++ + ")";
    }
    used.add(name);
    if (!renamed.has(original)) renamed.set(original, name);
    return { ...node, name };
  });

  // 保留节点之间的 dialer-proxy 引用
  config.proxies.forEach((node) => {
    if (renamed.has(node["dialer-proxy"])) {
      node["dialer-proxy"] = renamed.get(node["dialer-proxy"]);
    }
  });

  const names = config.proxies.map(node => node.name);

  // 重建主组和分类策略组
  config["proxy-groups"] = [
    { name: "PROXY", type: "select", icon: icon("PROXY"), proxies: [...names] },
    ...categories.map(name => ({
      name,
      type: "select",
      icon: icon(name),
      proxies: directFirst.has(name)
        ? ["DIRECT", "PROXY", ...names]
        : ["PROXY", "DIRECT", ...names]
    }))
  ];

  // 重建远程规则集
  config["rule-providers"] = {};
  categories.forEach(name => {
    config["rule-providers"][name] = {
      type: "http",
      behavior: "classical",
      format: "text",
      url: base + "/" + name + ".list",
      path: "./ruleset/fisholv/" + name + ".list",
      interval: 86400
    };
  });

  // 清除旧规则，按指定顺序分流
  config.rules = [
    ...categories.map(name => "RULE-SET," + name + "," + name),
    "MATCH,PROXY"
  ];

  delete config["proxy-providers"];
  delete config["sub-rules"];
  config.mode = "rule";

  return config;
};
