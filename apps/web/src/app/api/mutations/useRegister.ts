import { useMutation } from "@tanstack/react-query";

import { ApiClient } from "@/app/api/api-client";
import {
  registerSchema,
  type RegisterInput,
} from "@/app/modules/Auth/auth.schemas";

export function useRegister() {
  return useMutation({
    mutationFn: async (input: RegisterInput) => {
      const payload = registerSchema.parse(input);
      const response =
        await ApiClient.api.registerApiV1AuthRegisterPost(payload);
      return response.data;
    },
  });
}
