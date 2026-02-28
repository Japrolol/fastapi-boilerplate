import { useMutation } from "@tanstack/react-query";

import { ApiClient } from "@/app/api/api-client";
import { useCurrentUserStore } from "@/app/modules/Auth/useCurrentUserStore";

export function useLogout() {
  const { setCurrentUser } = useCurrentUserStore();

  return useMutation({
    mutationFn: async () => {
      const response = await ApiClient.api.logoutApiV1AuthLogoutPost();
      return response.data;
    },
    onSuccess: () => {
      setCurrentUser(undefined);
    },
  });
}
