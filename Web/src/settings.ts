
// 引入fast-crud及其类型工具
import {FastCrud, useTypes} from '@fast-crud/fast-crud';
// 从 useTypes 中获取 getType 函数，用于获取组件类型相关信息
const {getType} = useTypes();
import '@fast-crud/fast-crud/dist/style.css';// 引入 fast-crud 的 CSS 样式文件
import {setLogger} from '@fast-crud/fast-crud';// 引入 fast-crud 的日志设置函数
import {getBaseURL} from '/@/utils/baseUrl';// 引入获取基础 URL 的工具函数
// element
import ui from '@fast-crud/ui-element';// 引入基于 Element UI 的 fast-crud 插件
import {request} from '/@/utils/service';// 引入项目中自定义的请求函数
//扩展包
import {FsExtendsEditor, FsExtendsUploader } from '@fast-crud/fast-extends';// 引入 fast-crud 的扩展插件，包括富文本编辑器和文件上传器
import '@fast-crud/fast-extends/dist/style.css';// 引入 fast-crud 扩展插件的 CSS 样式文件
import {successNotification} from '/@/utils/message';// 引入项目中自定义的成功通知函数
import XEUtils from "xe-utils";// 引入 xe-utils 工具库，用于处理数据转换等操作
export default {// 导出一个默认的对象，该对象包含一个 install 方法，用于安装插件
    async install(app: any, options: any) {
        // 先安装ui
        app.use(ui);  // 先安装基于 Element UI 的 fast-crud 插件
        // 然后安装FastCrud
        app.use(FastCrud, {// 然后安装 FastCrud 插件，并进行相关配置
            //i18n, //i18n配置，可选，默认使用中文，具体用法请看demo里的 src/i18n/index.js 文件
            // 此处配置公共的dictRequest（字典请求）
            async dictRequest({dict,url}: any) { // 配置公共的字典请求函数
                const {isTree} = dict // 从 dict 中解构出 isTree 字段，用于判断是否需要将数据转换为树形结构
                //根据dict的url，异步返回一个字典数组 // 发送请求获取字典数据
                return await request({url: url, params: dict.params || {}}).then((res: any) => {
                    if (isTree) {// 如果需要转换为树形结构，则使用 XEUtils.toArrayTree 函数进行转换
                        return XEUtils.toArrayTree(res.data, {parentKey: 'parent'})
                    }
                    return res.data  // 否则直接返回数据
                });
            },
              // 配置公共的 CRUD 选项
            commonOptions() {
                return {
                    request: {
                        //接口请求配置
                        //你项目后台接口大概率与fast-crud所需要的返回结构不一致，所以需要配置此项
                          // 配置请求参数转换函数，将 fast-crud 的请求参数转换为项目接口所需的格式
                        transformQuery: ({page, form, sort}: any) => {
                            if (sort.asc !== undefined) {  // 如果 sort.asc 存在，则根据排序规则添加 ordering 字段到 form 中
                                form['ordering'] = `${sort.asc ? '' : '-'}${sort.prop}`;
                            }
                            //转换为你pageRequest所需要的请求参数结构 // 返回转换后的请求参数
                            return {page: page.currentPage, limit: page.pageSize, ...form};
                        },
                        transformRes: ({res}: any) => { // 配置响应数据转换函数，将项目接口的响应数据转换为 fast-crud 所需的格式
                            //将pageRequest的返回数据，转换为fast-crud所需要的格式
                            //return {records,currentPage,pageSize,total};
                            return {records: res.data, currentPage: res.page, pageSize: res.limit, total: res.total};
                        },
                    },
                    form: {// 配置表单提交后的回调函数
                        afterSubmit(ctx: any) {
                            // 增加crud提示// 如果响应码为 2000，则显示成功通知
                            if (ctx.res.code == 2000) {
                                successNotification(ctx.res.msg);
                            }
                        },
                    },
                    /* search: {
                        layout: 'multi-line',
                        collapse: true,
                        col: {
                            span: 4,
                        },
                        options: {
                            labelCol: {
                                style: {
                                    width: '100px',
                                },
                            },
                        },
                    }, */
                };
            },
            logger: { off: { tableColumns: false } }  // 配置日志设置，关闭 tableColumns 相关的日志
        });
        //富文本// 安装富文本编辑器扩展插件，并配置编辑器宽度
        app.use(FsExtendsEditor, {
            wangEditor: {
                width: 300,
            },
        });
        // 文件上传  // 安装文件上传扩展插件，并进行相关配置
        app.use(FsExtendsUploader, {
            defaultType: "form",
            form: {
                action: `/api/system/file/`,
                name: "file",
                withCredentials: false, // 配置文件上传请求函数
                uploadRequest: async ({ action, file, onProgress }: { action: string; file: any; onProgress: Function }) => {
                    // @ts-ignore  // 创建一个 FormData 对象，用于存储文件数据
                    const data = new FormData();
                    data.append("file", file);
                    // 发送文件上传请求
                    return await request({
                        url: action,
                        method: "post",
                        timeout: 60000,
                        headers: {
                            "Content-Type": "multipart/form-data"
                        },
                        data,
                         // 监听上传进度，并调用 onProgress 函数更新进度
                        onUploadProgress: (p: any) => {
                            onProgress({percent: Math.round((p.loaded / p.total) * 100)});
                        }
                    });
                }, // 配置文件上传成功后的处理函数
                successHandle(ret: any) {
                    // 上传完成后的结果处理， 此处应返回格式为{url:xxx,key:xxx}
                    return {
                        url: getBaseURL(ret.data.url),
                        key: ret.data.id,
                        ...ret.data
                    };
                }
            },   // 配置值构建函数，用于处理文件 URL
                valueBuilder(context: any){
                    const { row, key } = context
                    return getBaseURL(row[key])
                }
        })
   // 设置日志级别为 error
        setLogger({level: 'error'});
        // 设置自动染色// 设置自动染色，为字典组件的列设置颜色和对齐方式
        const dictComponentList = ['dict-cascader', 'dict-checkbox', 'dict-radio', 'dict-select', 'dict-switch', 'dict-tree'];
        dictComponentList.forEach((val) => {
            getType(val).column.component.color = 'auto';
            getType(val).column.align = 'center';
        });
        // 设置placeholder 的默认值/ 设置 placeholder 的默认值，为输入组件的搜索、表单和列设置占位符和对齐方式
        const placeholderComponentList = [
            {key: 'text', placeholder: "请输入"},
            {key: 'textarea', placeholder: "请输入"},
            {key: 'input', placeholder: "请输入"},
            {key: 'password', placeholder: "请输入"}
        ]
        placeholderComponentList.forEach((val) => {
            if (getType(val.key)?.search?.component) {
                getType(val.key).search.component.placeholder = val.placeholder;
            } else if (getType(val.key)?.search) {
                getType(val.key).search.component = {placeholder: val.placeholder};
            }
            if (getType(val.key)?.form?.component) {
                getType(val.key).form.component.placeholder = val.placeholder;
            } else if (getType(val.key)?.form) {
                getType(val.key).form.component = {placeholder: val.placeholder};
            }
            if (getType(val.key)?.column?.align) {
                getType(val.key).column.align = 'center'
            } else if (getType(val.key)?.column) {
                getType(val.key).column = {align: 'center'};
            } else if (getType(val.key)) {
                getType(val.key).column = {align: 'center'};
            }
        });
    },
};
