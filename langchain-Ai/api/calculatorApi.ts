/**
 * Calculator API Service Module
 * 计算器 API 服务模块
 * 处理与 Python FastAPI 后端的通信
 */

// TypeScript interfaces for type safety
// TypeScript 类型接口定义

/**
 * 计算记录条目接口
 * @interface CalculationEntry
 */
export interface CalculationEntry {
  /** 计算表达式，如 "1 + 2" */
  expression: string;
  /** 计算结果数值 */
  result: number;
  /** 记录时间戳 (ISO 8601 格式) */
  timestamp: string;
}

/**
 * API 响应接口
 * @interface ApiResponse
 */
export interface ApiResponse {
  /** 操作是否成功 */
  success: boolean;
  /** 响应消息 */
  message: string;
  /** 可选的计算记录数据 */
  data?: CalculationEntry;
}

/**
 * API 错误接口
 * @interface ApiError
 */
export interface ApiError {
  /** 错误信息描述 */
  error: string;
  /** HTTP 状态码 (0 表示网络错误) */
  status: number;
}

// Configuration
// 配置常量

/** API 基础 URL 地址 */
const API_BASE_URL = 'http://localhost:8000';

/** 请求超时时间 (毫秒) */
const REQUEST_TIMEOUT = 5000;

/** 健康检查超时时间 (毫秒) */
const HEALTH_CHECK_TIMEOUT = 3000;

/**
 * 发送计算结果到后端 API
 * 将完成的计算记录保存到服务器
 *
 * @async
 * @function sendCalculationToBackend
 * @param {CalculationEntry} entry - 要发送的计算记录条目
 * @returns {Promise<ApiResponse>} 返回 API 响应对象
 * @throws {ApiError} 当请求失败时抛出错误
 *
 * @example
 * const entry = {
 *   expression: "1 + 2",
 *   result: 3,
 *   timestamp: new Date().toISOString()
 * };
 * try {
 *   const response = await sendCalculationToBackend(entry);
 *   console.log(response.message);
 * } catch (error) {
 *   console.error(error.error);
 * }
 */
export async function sendCalculationToBackend(entry: CalculationEntry): Promise<ApiResponse> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT);

  try {
    const response = await fetch(`${API_BASE_URL}/api/calculations`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        expression: entry.expression,
        result: entry.result,
        timestamp: entry.timestamp,
      }),
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ error: 'Unknown error' }));
      const error: ApiError = {
        error: errorData.error || `HTTP ${response.status}: ${response.statusText}`,
        status: response.status,
      };
      throw error;
    }

    const data: ApiResponse = await response.json();
    return data;
  } catch (error) {
    clearTimeout(timeoutId);

    // Handle different error types
    // 处理不同类型的错误
    if (error instanceof Error) {
      // 超时错误
      if (error.name === 'AbortError') {
        const apiError: ApiError = {
          error: 'Request timeout - server did not respond in time',
          status: 408,
        };
        throw apiError;
      }

      // 网络错误 (服务器无法访问)
      const apiError: ApiError = {
        error: 'Network error - unable to connect to server',
        status: 0,
      };
      throw apiError;
    }

    // 如果已经是 ApiError 类型，直接抛出
    throw error;
  }
}

/**
 * 从后端获取计算历史记录
 * 获取服务器上保存的所有计算记录
 *
 * @async
 * @function fetchCalculationHistory
 * @returns {Promise<CalculationEntry[]>} 返回计算记录数组（按时间倒序）
 * @throws {ApiError} 当请求失败时抛出错误
 *
 * @example
 * try {
 *   const history = await fetchCalculationHistory();
 *   history.forEach(entry => {
 *     console.log(`${entry.expression} = ${entry.result}`);
 *   });
 * } catch (error) {
 *   console.error('Failed to fetch history:', error.error);
 * }
 */
export async function fetchCalculationHistory(): Promise<CalculationEntry[]> {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), REQUEST_TIMEOUT);

  try {
    const response = await fetch(`${API_BASE_URL}/api/calculations`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
      signal: controller.signal,
    });

    clearTimeout(timeoutId);

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ error: 'Unknown error' }));
      const error: ApiError = {
        error: errorData.error || `HTTP ${response.status}: ${response.statusText}`,
        status: response.status,
      };
      throw error;
    }

    const data: CalculationEntry[] = await response.json();
    return data;
  } catch (error) {
    clearTimeout(timeoutId);

    if (error instanceof Error) {
      // 超时错误
      if (error.name === 'AbortError') {
        const apiError: ApiError = {
          error: 'Request timeout - server did not respond in time',
          status: 408,
        };
        throw apiError;
      }

      // 网络错误
      const apiError: ApiError = {
        error: 'Network error - unable to connect to server',
        status: 0,
      };
      throw apiError;
    }

    throw error;
  }
}

/**
 * 后端 API 健康检查
 * 检测后端服务是否可用
 *
 * @async
 * @function checkBackendHealth
 * @returns {Promise<boolean>} 返回布尔值表示后端是否可用
 *                       - true: 后端服务正常运行
 *                       - false: 后端服务不可用或无响应
 *
 * @example
 * const isHealthy = await checkBackendHealth();
 * if (isHealthy) {
 *   console.log('Backend is available');
 * } else {
 *   console.log('Backend is not reachable');
 * }
 */
export async function checkBackendHealth(): Promise<boolean> {
  try {
    const response = await fetch(`${API_BASE_URL}/health`, {
      method: 'GET',
      signal: AbortSignal.timeout(HEALTH_CHECK_TIMEOUT),
    });
    return response.ok;
  } catch {
    return false;
  }
}