// 导入必要的工具和类型
import { request } from '/@/utils/service';
import { PageQuery, AddReq, DelReq, EditReq, InfoReq } from '@fast-crud/fast-crud';
import { apiPrefix } from '/@/views/system/messageCenter/api';
// 获取用户信息的API
export function GetUserInfo(query: PageQuery) {
	return request({
		url: '/api/system/user/user_info/',
		method: 'get',
		params: query,
	});
}

/**
 * 更新用户信息
 * @param data
 */
// 更新用户信息的API
export function updateUserInfo(data: AddReq) {
	return request({
		url: '/api/system/user/update_user_info/',
		method: 'put',
		data: data,
	});
}

/**
 * 获取自己接收的消息
 * @param query
 * @returns {*}
 * @constructor
 */
// 获取个人消息的API
export function GetSelfReceive(query: PageQuery) {
	return request({
		url: '/api/system/message_center/get_self_receive/',
		method: 'get',
		params: query,
	});
}

/***
 * 修改密码
 * @param data
 */
// 修改密码的API
export function UpdatePassword(data: EditReq) {
	return request({
		url: '/api/system/user/change_password/',
		method: 'put',
		data: data,
	});
}

/***
 * 上传头像
 * @param data
 */
// 上传头像的API
export function uploadAvatar(data: AddReq) {
	return request({
		url: 'api/system/file/',
		method: 'post',
		data: data,
		headers: {
			'Content-Type': 'multipart/form-data',
		},
	});
}
