import { useMutation } from "@tanstack/react-query";

import { ApiClient } from "@/app/api/api-client";
import { loginSchema, type LoginInput } from "@/app/modules/Auth/auth.schemas";

export function useLogin() {
  return useMutation({
    mutationFn: async (input: LoginInput) => {
      const payload = loginSchema.parse(input);
      const response = await ApiClient.api.loginApiV1AuthLoginPost(payload);
      return response.data;
    },
  });
}
