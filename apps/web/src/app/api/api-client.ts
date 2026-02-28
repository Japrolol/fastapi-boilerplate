import { queryClient } from "@/app/api/queryClient";
import { useCurrentUserStore } from "@/app/modules/Auth/useCurrentUserStore";

import { API } from "./generated-api";

const appBaseUrl = import.meta.env.VITE_APP_URL;

export const ApiClient = new API(appBaseUrl);

ApiClient.instance.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.config?.url?.includes("/logout")) {
      return Promise.reject(error);
    }

    if (
      error.response?.status === 401 &&
      !error.config?._retry &&
      useCurrentUserStore.getState().currentUser
    ) {
      error.config._retry = true;
      useCurrentUserStore.getState().setCurrentUser(undefined);
      queryClient.clear();
    }

    return Promise.reject(error);
  },
);
