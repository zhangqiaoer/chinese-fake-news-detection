import axios from 'axios';
// 创建一个 Axios 实例// 创建一个axios实例，用于发送HTTP请求
// baseURL 是 Django API 的基础 URL，后续所有通过该实例发送的请求都会以这个 URL 为前缀
// withCredentials 用于控制是否在请求中携带 cookie，这里设置为 false 表示不携带
// headers 设置了请求头的 Content-Type 为 application/json，表明请求体的数据格式为 JSON
const instance = axios.create({
    baseURL: 'http://10.18.1.48:8001/', // Django API 的基础 URL // 后端接口的基础URL
    withCredentials: false, // 如果不需要携带 cookie，设为 false
    headers: {
        'Content-Type': 'application/json',
    },
});

// 请求拦截器
// 在请求发送之前对请求配置进行处理
// config 是请求的配置对象，包含请求的 URL、方法、参数等信息
// 这里直接返回 config 表示不对请求配置进行修改
// 如果请求出现错误，通过 Promise.reject 将错误抛出
instance.interceptors.request.use(
    config => {
        return config;
    },
    error => {
        return Promise.reject(error);
    }
);

// 响应拦截器
// 在接收到响应之后对响应数据进行处理
// response 是服务器返回的响应对象，包含响应状态码、响应头、响应数据等信息
// 这里直接返回 response 表示不对响应数据进行修改
// 如果响应出现错误，通过 Promise.reject 将错误抛出
instance.interceptors.response.use(
    response => {
        return response;
    },
    error => {
        return Promise.reject(error);
    }
);
// 导出 Axios 实例，以便在其他模块中使用
export default instance;