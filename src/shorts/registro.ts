// Generado por tools/registro.py
import {agujero, FichaA} from './Agujero';
import {cabe} from './CabeMundo';
import SAbo from './A_bo.json'; import DAbo from './A_bo_dur.json'; import PAbo from './A_bo_pal.json'; import CAbo from './A_bo_cfg.json';
import SAbr from './A_br.json'; import DAbr from './A_br_dur.json'; import PAbr from './A_br_pal.json'; import CAbr from './A_br_cfg.json';
import SAco from './A_co.json'; import DAco from './A_co_dur.json'; import PAco from './A_co_pal.json'; import CAco from './A_co_cfg.json';
import SAcr from './A_cr.json'; import DAcr from './A_cr_dur.json'; import PAcr from './A_cr_pal.json'; import CAcr from './A_cr_cfg.json';
import SAcu from './A_cu.json'; import DAcu from './A_cu_dur.json'; import PAcu from './A_cu_pal.json'; import CAcu from './A_cu_cfg.json';
import SAdo from './A_do.json'; import DAdo from './A_do_dur.json'; import PAdo from './A_do_pal.json'; import CAdo from './A_do_cfg.json';
import SAec from './A_ec.json'; import DAec from './A_ec_dur.json'; import PAec from './A_ec_pal.json'; import CAec from './A_ec_cfg.json';
import SAgt from './A_gt.json'; import DAgt from './A_gt_dur.json'; import PAgt from './A_gt_pal.json'; import CAgt from './A_gt_cfg.json';
import SAhn from './A_hn.json'; import DAhn from './A_hn_dur.json'; import PAhn from './A_hn_pal.json'; import CAhn from './A_hn_cfg.json';
import SAmx from './A_mx.json'; import DAmx from './A_mx_dur.json'; import PAmx from './A_mx_pal.json'; import CAmx from './A_mx_cfg.json';
import SAni from './A_ni.json'; import DAni from './A_ni_dur.json'; import PAni from './A_ni_pal.json'; import CAni from './A_ni_cfg.json';
import SApa from './A_pa.json'; import DApa from './A_pa_dur.json'; import PApa from './A_pa_pal.json'; import CApa from './A_pa_cfg.json';
import SApy from './A_py.json'; import DApy from './A_py_dur.json'; import PApy from './A_py_pal.json'; import CApy from './A_py_cfg.json';
import SAsv from './A_sv.json'; import DAsv from './A_sv_dur.json'; import PAsv from './A_sv_pal.json'; import CAsv from './A_sv_cfg.json';
import SAuy from './A_uy.json'; import DAuy from './A_uy_dur.json'; import PAuy from './A_uy_pal.json'; import CAuy from './A_uy_cfg.json';
import SAve from './A_ve.json'; import DAve from './A_ve_dur.json'; import PAve from './A_ve_pal.json'; import CAve from './A_ve_cfg.json';
import SCcl from './C_cl.json'; import DCcl from './C_cl_dur.json'; import PCcl from './C_cl_pal.json'; import CCcl from './C_cl_cfg.json'; import GCcl from './C_cl_geo.json';
import SCpa from './C_pa.json'; import DCpa from './C_pa_dur.json'; import PCpa from './C_pa_pal.json'; import CCpa from './C_pa_cfg.json'; import GCpa from './C_pa_geo.json';
import SCsv from './C_sv.json'; import DCsv from './C_sv_dur.json'; import PCsv from './C_sv_pal.json'; import CCsv from './C_sv_cfg.json'; import GCsv from './C_sv_geo.json';
void cabe;
export const CORTOS: Record<string, {Comp: React.FC; DUR: number}> = {
  'A-bo': agujero(CAbo as unknown as FichaA, SAbo, DAbo, PAbo),
  'A-br': agujero(CAbr as unknown as FichaA, SAbr, DAbr, PAbr),
  'A-co': agujero(CAco as unknown as FichaA, SAco, DAco, PAco),
  'A-cr': agujero(CAcr as unknown as FichaA, SAcr, DAcr, PAcr),
  'A-cu': agujero(CAcu as unknown as FichaA, SAcu, DAcu, PAcu),
  'A-do': agujero(CAdo as unknown as FichaA, SAdo, DAdo, PAdo),
  'A-ec': agujero(CAec as unknown as FichaA, SAec, DAec, PAec),
  'A-gt': agujero(CAgt as unknown as FichaA, SAgt, DAgt, PAgt),
  'A-hn': agujero(CAhn as unknown as FichaA, SAhn, DAhn, PAhn),
  'A-mx': agujero(CAmx as unknown as FichaA, SAmx, DAmx, PAmx),
  'A-ni': agujero(CAni as unknown as FichaA, SAni, DAni, PAni),
  'A-pa': agujero(CApa as unknown as FichaA, SApa, DApa, PApa),
  'A-py': agujero(CApy as unknown as FichaA, SApy, DApy, PApy),
  'A-sv': agujero(CAsv as unknown as FichaA, SAsv, DAsv, PAsv),
  'A-uy': agujero(CAuy as unknown as FichaA, SAuy, DAuy, PAuy),
  'A-ve': agujero(CAve as unknown as FichaA, SAve, DAve, PAve),
  'C-cl': cabe('C_cl', CCcl, SCcl, DCcl, PCcl, GCcl),
  'C-pa': cabe('C_pa', CCpa, SCpa, DCpa, PCpa, GCpa),
  'C-sv': cabe('C_sv', CCsv, SCsv, DCsv, PCsv, GCsv),
};
