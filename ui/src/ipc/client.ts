import { invoke } from "@tauri-apps/api/core";
import { open, save } from "@tauri-apps/plugin-dialog";
import type {
  ComparisonLine,
  FieldExplanation,
  FormDetailResult,
  IngestionPayload,
  JurisdictionSummary,
  PortalGuidePayload,
  ReturnEvaluationSummary,
  TaxReturnInput,
} from "../types/swiftfile";

export async function rpcCall<T>(
  method: string,
  params: Record<string, unknown> = {}
): Promise<T> {
  return invoke<T>("rpc_call", { method, params });
}

export async function restartSidecar(): Promise<void> {
  return invoke<void>("restart_sidecar");
}

export const dialogs = {
  pickFiledReturn: async (): Promise<string | null> => {
    const selected = await open({
      title: "Compare Filed Return",
      multiple: false,
      directory: false,
      filters: [{ name: "Filed tax return", extensions: ["pdf"] }],
    });
    return typeof selected === "string" ? selected : null;
  },

  pickOpenReturnFile: async (): Promise<string | null> => {
    const selected = await open({
      title: "Open Encrypted SwiftFile Return",
      multiple: false,
      directory: false,
      filters: [{ name: "SwiftFile Return", extensions: ["swiftfile"] }],
    });
    return typeof selected === "string" ? selected : null;
  },

  pickSaveReturnFile: async (taxYear: number): Promise<string | null> => {
    const selected = await save({
      title: "Save Encrypted SwiftFile Return",
      defaultPath: `swiftfile-${taxYear}.swiftfile`,
      filters: [{ name: "SwiftFile Return", extensions: ["swiftfile"] }],
    });
    return selected ?? null;
  },

  pickImportDocumentFile: async (): Promise<string | null> => {
    const selected = await open({
      title: "Import Digital Tax Form (PDF, CSV, or TXF)",
      multiple: false,
      directory: false,
      filters: [
        { name: "Tax Documents (PDF, CSV, TXF)", extensions: ["pdf", "csv", "txf"] },
      ],
    });
    return typeof selected === "string" ? selected : null;
  },

  pickExportDirectory: async (): Promise<string | null> => {
    const selected = await open({
      title: "Select Folder for Filing Packet Export",
      multiple: false,
      directory: true,
    });
    return typeof selected === "string" ? selected : null;
  },
};

export const swiftfileApi = {
  comparisonLines: ({ jurisdiction, tax_year, active_return_form_id }: JurisdictionSummary) =>
    rpcCall<ComparisonLine[]>("eval.comparison_lines", {
      jurisdiction, tax_year, form_id: active_return_form_id,
    }),

  readFiledReturn: ({ jurisdiction, tax_year, active_return_form_id }: JurisdictionSummary, path: string) =>
    rpcCall<Record<string, string>>("ingest.filed_return", {
      jurisdiction, tax_year, form_id: active_return_form_id, path,
    }),

  systemInfo: () =>
    rpcCall<{
      taxpack_root: string;
      available_packs: { jurisdiction: string; tax_year: number }[];
    }>("system.info"),

  evaluateReturn: (returnInput: TaxReturnInput) =>
    rpcCall<ReturnEvaluationSummary>("return.evaluate", { return_input: returnInput }),

  openReturn: (path: string, passphrase: string) =>
    rpcCall<{
      meta: { tax_year: number; updated_at: string; schema_version: number };
      return_input: TaxReturnInput;
      evaluation: ReturnEvaluationSummary;
    }>("return.open", { path, passphrase }),

  saveReturn: (path: string, passphrase: string, returnInput: TaxReturnInput) =>
    rpcCall<{ tax_year: number; updated_at: string; schema_version: number }>("return.save", {
      path,
      passphrase,
      return_input: returnInput,
    }),

  parseDocumentFile: (path: string, filerId = "filer_1") =>
    rpcCall<IngestionPayload>("ingest.parse_file", { path, filer_id: filerId }),

  previewImportPage: (path: string, page: number) =>
    rpcCall<string>("ingest.preview_page", { path, page }),

  getForm: (jurisdiction: string, formId: string) =>
    rpcCall<FormDetailResult>("eval.get_form", { jurisdiction, form_id: formId }),

  explainField: (jurisdiction: string, fieldId: string) =>
    rpcCall<FieldExplanation | null>("eval.explain_field", {
      jurisdiction,
      field_id: fieldId,
    }),

  previewPdf: (jurisdiction: string, formId: string) =>
    rpcCall<{ form_id: string; pdf_base64: string }>("export.preview_pdf", {
      jurisdiction,
      form_id: formId,
    }),

  portalGuide: (jurisdiction: string) =>
    rpcCall<PortalGuidePayload>("export.portal_guide", { jurisdiction }),

  exportFilingPacket: (outputDir: string, flatten = false) =>
    rpcCall<
      Record<
        string,
        {
          combined_pdf_path: string;
          portal_guide_html_path: string;
          forms: { form_id: string; title: string; pdf_path: string; populated_widgets: number }[];
        }
      >
    >("export.filing_packet", { output_dir: outputDir, flatten }),
};
