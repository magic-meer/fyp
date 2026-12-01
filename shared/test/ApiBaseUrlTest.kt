package com.meher.jawhar.data.api

import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse

class ApiBaseUrlTest {
    @Test
    fun `render url is the deployed backend`() {
        assertEquals("https://fyp-obss.onrender.com", RENDER_API_BASE_URL)
    }

    @Test
    fun `default base url uses deployed backend for all targets`() {
        val api = ApiClient()
        try {
            assertEquals(RENDER_API_BASE_URL, api.baseUrl)
            assertEquals(RENDER_API_BASE_URL, api.currentBaseUrl)
            assertFalse(api.isUsingLocalBackend)
        } finally {
            api.http.close()
        }
    }

    @Test
    fun `resolveBaseUrl always uses deployed backend without probing local`() {
        val api = ApiClient()
        try {
            api.resolveBaseUrl()
            assertEquals(RENDER_API_BASE_URL, api.currentBaseUrl)
            assertFalse(api.isUsingLocalBackend)
        } finally {
            api.http.close()
        }
    }
}
