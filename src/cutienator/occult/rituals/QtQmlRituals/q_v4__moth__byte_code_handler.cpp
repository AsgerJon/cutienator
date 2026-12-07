//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qv4bytecodehandler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qv4bytecodehandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QV4::Moth::ByteCodeHandler that Python can take functions over in. Every QV4::Moth::ByteCodeHandler
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall0)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall1)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall2)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall3)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall4)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall5)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall6)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall7)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall8)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall9)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall10)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall11)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall12)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall13)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall14)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall15)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall16)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall17)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall18)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall19)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall20)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall21)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall22)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall23)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall24)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall25)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall26)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall27)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall28)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall29)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall30)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall31)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall32)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall33)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall34)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall35)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall36)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall37)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall38)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall39)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall40)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall41)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall42)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall43)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall44)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall45)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall46)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall47)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall48)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall49)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall50)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall51)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall52)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall53)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall54)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall55)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall56)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall57)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall58)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall59)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall60)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall61)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall62)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall63)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall64)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall65)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall66)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall67)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall68)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall69)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall70)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall71)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall72)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall73)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall74)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall75)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall76)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall77)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall78)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall79)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall80)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall81)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall82)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall83)(const void *, int, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall84)(const void *, int, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall85)(const void *, int, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall86)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall87)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall88)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall89)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall90)(const void *, int, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall91)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall92)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall93)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall94)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall95)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall96)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall97)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall98)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall99)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall100)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall101)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall102)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall103)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall104)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall105)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall106)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall107)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall108)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall109)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall110)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall111)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall112)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall113)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall114)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall115)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall116)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall117)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall118)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall119)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall120)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall121)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall122)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall123)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall124)(const void *, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall125)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall126)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall127)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall128)(const void *, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall129)(const void *, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall130)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall131)(const void *, int, int, int, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall132)(const void *, int *);
typedef int (*CuteQV4_Moth_ByteCodeHandlerCall133)(const void *, int, int *);
typedef void (*CuteQV4_Moth_ByteCodeHandlerCall134)(const void *, int, int *);
class CuteQV4_Moth_ByteCodeHandler : public QV4::Moth::ByteCodeHandler {
public:
  using QV4::Moth::ByteCodeHandler::ByteCodeHandler;
  void *taken[135] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_RetEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_LoadConstEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_LoadZeroEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_LoadTrueEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_LoadFalseEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_LoadNullEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler22generate_LoadUndefinedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler16generate_LoadIntEi")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_LoadRuntimeStringEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_MoveConstEii")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler16generate_LoadRegEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_StoreRegEi")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler16generate_MoveRegEii")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_LoadImportEi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_LoadLocalEi")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_StoreLocalEi")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler24generate_LoadScopedLocalEii")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_StoreScopedLocalEii")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_MoveRegExpEii")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_LoadClosureEi")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_LoadNameEi")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_LoadGlobalLookupEi")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler37generate_LoadQmlContextPropertyLookupEi")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler24generate_StoreNameSloppyEi")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler24generate_StoreNameStrictEi")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_LoadElementEi")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_StoreElementEii")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_LoadPropertyEi")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler29generate_LoadOptionalPropertyEii")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_GetLookupEi")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_GetOptionalLookupEii")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler22generate_StorePropertyEii")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_SetLookupEii")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_LoadSuperPropertyEi")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler27generate_StoreSuperPropertyEi")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler28generate_ConvertThisToObjectEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_ToObjectEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler13generate_JumpEi")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_JumpTrueEi")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_JumpFalseEi")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler24generate_JumpNoExceptionEi")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_JumpNotUndefinedEi")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_CheckExceptionEv")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_CmpEqNullEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_CmpNeNullEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_CmpEqIntEi")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_CmpNeIntEi")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpEqEi")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpNeEi")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpGtEi")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpGeEi")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpLtEi")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpLeEi")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_CmpStrictEqualEi")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_CmpStrictNotEqualEi")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_CmpInEi")) {
      taken[55] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler22generate_CmpInstanceOfEi")) {
      taken[56] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler13generate_UNotEv")) {
      taken[57] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_UPlusEv")) {
      taken[58] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler15generate_UMinusEv")) {
      taken[59] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler15generate_UComplEv")) {
      taken[60] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_IncrementEv")) {
      taken[61] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_DecrementEv")) {
      taken[62] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_AddEi")) {
      taken[63] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler15generate_BitAndEi")) {
      taken[64] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_BitOrEi")) {
      taken[65] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler15generate_BitXorEi")) {
      taken[66] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler13generate_UShrEi")) {
      taken[67] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_ShrEi")) {
      taken[68] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_ShlEi")) {
      taken[69] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_BitAndConstEi")) {
      taken[70] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_BitOrConstEi")) {
      taken[71] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_BitXorConstEi")) {
      taken[72] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_UShrConstEi")) {
      taken[73] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_ShrConstEi")) {
      taken[74] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_ShlConstEi")) {
      taken[75] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_ExpEi")) {
      taken[76] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_MulEi")) {
      taken[77] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_DivEi")) {
      taken[78] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_ModEi")) {
      taken[79] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler12generate_SubEi")) {
      taken[80] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler11generate_AsEi")) {
      taken[81] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_CallValueEiii")) {
      taken[82] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_CallWithReceiverEiiii")) {
      taken[83] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_CallPropertyEiiii")) {
      taken[84] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler27generate_CallPropertyLookupEiiii")) {
      taken[85] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_CallNameEiii")) {
      taken[86] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler31generate_CallPossiblyDirectEvalEii")) {
      taken[87] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_CallGlobalLookupEiii")) {
      taken[88] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler37generate_CallQmlContextPropertyLookupEiii")) {
      taken[89] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_CallWithSpreadEiiii")) {
      taken[90] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_ConstructEiii")) {
      taken[91] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler28generate_ConstructWithSpreadEiii")) {
      taken[92] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_SetUnwindHandlerEi")) {
      taken[93] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_UnwindDispatchEv")) {
      taken[94] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler22generate_UnwindToLabelEii")) {
      taken[95] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler30generate_DeadTemporalZoneCheckEi")) {
      taken[96] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_ThrowExceptionEv")) {
      taken[97] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_GetExceptionEv")) {
      taken[98] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_SetExceptionEv")) {
      taken[99] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_CreateCallContextEv")) {
      taken[100] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_PushCatchContextEii")) {
      taken[101] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler24generate_PushWithContextEv")) {
      taken[102] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_PushBlockContextEi")) {
      taken[103] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_CloneBlockContextEv")) {
      taken[104] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_PopContextEv")) {
      taken[105] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_GetIteratorEi")) {
      taken[106] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler21generate_IteratorNextEii")) {
      taken[107] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler22generate_IteratorCloseEv")) {
      taken[108] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler31generate_DestructureRestElementEv")) {
      taken[109] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler23generate_DeletePropertyEii")) {
      taken[110] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_DeleteNameEi")) {
      taken[111] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_TypeofNameEi")) {
      taken[112] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_TypeofValueEv")) {
      taken[113] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler19generate_DeclareVarEii")) {
      taken[114] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_DefineArrayEii")) {
      taken[115] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler28generate_DefineObjectLiteralEiii")) {
      taken[116] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler36generate_CreateMappedArgumentsObjectEv")) {
      taken[117] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler38generate_CreateUnmappedArgumentsObjectEv")) {
      taken[118] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler28generate_CreateRestParameterEi")) {
      taken[119] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_YieldEv")) {
      taken[120] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler18generate_YieldStarEv")) {
      taken[121] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler15generate_ResumeEi")) {
      taken[122] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler33generate_IteratorNextForYieldStarEiii")) {
      taken[123] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler20generate_CreateClassEiii")) {
      taken[124] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler29generate_LoadSuperConstructorEv")) {
      taken[125] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_PushScriptContextEi")) {
      taken[126] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler25generate_PopScriptContextEv")) {
      taken[127] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler40generate_InitializeBlockDeadTemporalZoneEii")) {
      taken[128] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler31generate_ThrowOnNullOrUndefinedEv")) {
      taken[129] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler26generate_GetTemplateObjectEi")) {
      taken[130] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler17generate_TailCallEiiii")) {
      taken[131] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14generate_DebugEv")) {
      taken[132] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler16startInstructionENS0_5Instr4TypeE")) {
      taken[133] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN3QV44Moth15ByteCodeHandler14endInstructionENS0_5Instr4TypeE")) {
      taken[134] = call;
      return true;
    }
    return false;
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Ret()
  void generate_Ret() override {
    if (taken[0]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall0 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadConst(int index)
  void generate_LoadConst(int index) override {
    if (taken[1]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall1 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall1>(taken[1]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadZero()
  void generate_LoadZero() override {
    if (taken[2]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall2 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadTrue()
  void generate_LoadTrue() override {
    if (taken[3]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall3 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadFalse()
  void generate_LoadFalse() override {
    if (taken[4]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall4 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadNull()
  void generate_LoadNull() override {
    if (taken[5]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall5 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadUndefined()
  void generate_LoadUndefined() override {
    if (taken[6]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall6 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadInt(int value)
  void generate_LoadInt(int value) override {
    if (taken[7]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall7 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall7>(taken[7]);
      call(this, value, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadRuntimeString(int
  //      stringId)
  void generate_LoadRuntimeString(int stringId) override {
    if (taken[8]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall8 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall8>(taken[8]);
      call(this, stringId, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_MoveConst(int constIndex,
  //      int destTemp)
  void generate_MoveConst(int constIndex, int destTemp) override {
    if (taken[9]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall9 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall9>(taken[9]);
      call(this, constIndex, destTemp, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadReg(int reg)
  void generate_LoadReg(int reg) override {
    if (taken[10]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall10 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall10>(taken[10]);
      call(this, reg, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreReg(int reg)
  void generate_StoreReg(int reg) override {
    if (taken[11]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall11 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall11>(taken[11]);
      call(this, reg, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_MoveReg(int srcReg, int
  //      destReg)
  void generate_MoveReg(int srcReg, int destReg) override {
    if (taken[12]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall12 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall12>(taken[12]);
      call(this, srcReg, destReg, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadImport(int index)
  void generate_LoadImport(int index) override {
    if (taken[13]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall13 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall13>(taken[13]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadLocal(int index)
  void generate_LoadLocal(int index) override {
    if (taken[14]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall14 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall14>(taken[14]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreLocal(int index)
  void generate_StoreLocal(int index) override {
    if (taken[15]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall15 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall15>(taken[15]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadScopedLocal(int scope,
  //      int index)
  void generate_LoadScopedLocal(int scope, int index) override {
    if (taken[16]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall16 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall16>(taken[16]);
      call(this, scope, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreScopedLocal(int scope,
  //      int index)
  void generate_StoreScopedLocal(int scope, int index) override {
    if (taken[17]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall17 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall17>(taken[17]);
      call(this, scope, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_MoveRegExp(int regExpId,
  //      int destReg)
  void generate_MoveRegExp(int regExpId, int destReg) override {
    if (taken[18]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall18 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall18>(taken[18]);
      call(this, regExpId, destReg, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadClosure(int value)
  void generate_LoadClosure(int value) override {
    if (taken[19]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall19 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall19>(taken[19]);
      call(this, value, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadName(int name)
  void generate_LoadName(int name) override {
    if (taken[20]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall20 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall20>(taken[20]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadGlobalLookup(int index)
  void generate_LoadGlobalLookup(int index) override {
    if (taken[21]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall21 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall21>(taken[21]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void
  //      QV4::Moth::ByteCodeHandler::generate_LoadQmlContextPropertyLookup
  //      (int index)
  void generate_LoadQmlContextPropertyLookup(int index) override {
    if (taken[22]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall22 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall22>(taken[22]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreNameSloppy(int name)
  void generate_StoreNameSloppy(int name) override {
    if (taken[23]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall23 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall23>(taken[23]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreNameStrict(int name)
  void generate_StoreNameStrict(int name) override {
    if (taken[24]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall24 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall24>(taken[24]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadElement(int base)
  void generate_LoadElement(int base) override {
    if (taken[25]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall25 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall25>(taken[25]);
      call(this, base, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreElement(int base, int
  //      index)
  void generate_StoreElement(int base, int index) override {
    if (taken[26]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall26 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall26>(taken[26]);
      call(this, base, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadProperty(int name)
  void generate_LoadProperty(int name) override {
    if (taken[27]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall27 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall27>(taken[27]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadOptionalProperty(int
  //      name, int offset)
  void generate_LoadOptionalProperty(int name, int offset) override {
    if (taken[28]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall28 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall28>(taken[28]);
      call(this, name, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_GetLookup(int index)
  void generate_GetLookup(int index) override {
    if (taken[29]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall29 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall29>(taken[29]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_GetOptionalLookup(int
  //      index, int offset)
  void generate_GetOptionalLookup(int index, int offset) override {
    if (taken[30]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall30 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall30>(taken[30]);
      call(this, index, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreProperty(int name, int
  //      base)
  void generate_StoreProperty(int name, int base) override {
    if (taken[31]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall31 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall31>(taken[31]);
      call(this, name, base, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_SetLookup(int index, int
  //      base)
  void generate_SetLookup(int index, int base) override {
    if (taken[32]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall32 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall32>(taken[32]);
      call(this, index, base, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadSuperProperty(int
  //      property)
  void generate_LoadSuperProperty(int property) override {
    if (taken[33]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall33 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall33>(taken[33]);
      call(this, property, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_StoreSuperProperty(int
  //      property)
  void generate_StoreSuperProperty(int property) override {
    if (taken[34]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall34 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall34>(taken[34]);
      call(this, property, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ConvertThisToObject()
  void generate_ConvertThisToObject() override {
    if (taken[35]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall35 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall35>(taken[35]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ToObject()
  void generate_ToObject() override {
    if (taken[36]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall36 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall36>(taken[36]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Jump(int offset)
  void generate_Jump(int offset) override {
    if (taken[37]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall37 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall37>(taken[37]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_JumpTrue(int offset)
  void generate_JumpTrue(int offset) override {
    if (taken[38]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall38 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall38>(taken[38]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_JumpFalse(int offset)
  void generate_JumpFalse(int offset) override {
    if (taken[39]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall39 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall39>(taken[39]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_JumpNoException(int offset)
  void generate_JumpNoException(int offset) override {
    if (taken[40]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall40 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall40>(taken[40]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_JumpNotUndefined(int
  //      offset)
  void generate_JumpNotUndefined(int offset) override {
    if (taken[41]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall41 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall41>(taken[41]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CheckException()
  void generate_CheckException() override {
    if (taken[42]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall42 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall42>(taken[42]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpEqNull()
  void generate_CmpEqNull() override {
    if (taken[43]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall43 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall43>(taken[43]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpNeNull()
  void generate_CmpNeNull() override {
    if (taken[44]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall44 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall44>(taken[44]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpEqInt(int lhs)
  void generate_CmpEqInt(int lhs) override {
    if (taken[45]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall45 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall45>(taken[45]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpNeInt(int lhs)
  void generate_CmpNeInt(int lhs) override {
    if (taken[46]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall46 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall46>(taken[46]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpEq(int lhs)
  void generate_CmpEq(int lhs) override {
    if (taken[47]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall47 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall47>(taken[47]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpNe(int lhs)
  void generate_CmpNe(int lhs) override {
    if (taken[48]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall48 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall48>(taken[48]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpGt(int lhs)
  void generate_CmpGt(int lhs) override {
    if (taken[49]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall49 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall49>(taken[49]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpGe(int lhs)
  void generate_CmpGe(int lhs) override {
    if (taken[50]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall50 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall50>(taken[50]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpLt(int lhs)
  void generate_CmpLt(int lhs) override {
    if (taken[51]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall51 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall51>(taken[51]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpLe(int lhs)
  void generate_CmpLe(int lhs) override {
    if (taken[52]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall52 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall52>(taken[52]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpStrictEqual(int lhs)
  void generate_CmpStrictEqual(int lhs) override {
    if (taken[53]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall53 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall53>(taken[53]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpStrictNotEqual(int lhs)
  void generate_CmpStrictNotEqual(int lhs) override {
    if (taken[54]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall54 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall54>(taken[54]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpIn(int lhs)
  void generate_CmpIn(int lhs) override {
    if (taken[55]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall55 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall55>(taken[55]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CmpInstanceOf(int lhs)
  void generate_CmpInstanceOf(int lhs) override {
    if (taken[56]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall56 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall56>(taken[56]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UNot()
  void generate_UNot() override {
    if (taken[57]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall57 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall57>(taken[57]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UPlus()
  void generate_UPlus() override {
    if (taken[58]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall58 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall58>(taken[58]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UMinus()
  void generate_UMinus() override {
    if (taken[59]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall59 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall59>(taken[59]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UCompl()
  void generate_UCompl() override {
    if (taken[60]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall60 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall60>(taken[60]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Increment()
  void generate_Increment() override {
    if (taken[61]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall61 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall61>(taken[61]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Decrement()
  void generate_Decrement() override {
    if (taken[62]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall62 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall62>(taken[62]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Add(int lhs)
  void generate_Add(int lhs) override {
    if (taken[63]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall63 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall63>(taken[63]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitAnd(int lhs)
  void generate_BitAnd(int lhs) override {
    if (taken[64]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall64 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall64>(taken[64]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitOr(int lhs)
  void generate_BitOr(int lhs) override {
    if (taken[65]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall65 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall65>(taken[65]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitXor(int lhs)
  void generate_BitXor(int lhs) override {
    if (taken[66]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall66 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall66>(taken[66]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UShr(int lhs)
  void generate_UShr(int lhs) override {
    if (taken[67]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall67 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall67>(taken[67]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Shr(int lhs)
  void generate_Shr(int lhs) override {
    if (taken[68]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall68 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall68>(taken[68]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Shl(int lhs)
  void generate_Shl(int lhs) override {
    if (taken[69]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall69 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall69>(taken[69]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitAndConst(int rhs)
  void generate_BitAndConst(int rhs) override {
    if (taken[70]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall70 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall70>(taken[70]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitOrConst(int rhs)
  void generate_BitOrConst(int rhs) override {
    if (taken[71]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall71 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall71>(taken[71]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_BitXorConst(int rhs)
  void generate_BitXorConst(int rhs) override {
    if (taken[72]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall72 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall72>(taken[72]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UShrConst(int rhs)
  void generate_UShrConst(int rhs) override {
    if (taken[73]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall73 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall73>(taken[73]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ShrConst(int rhs)
  void generate_ShrConst(int rhs) override {
    if (taken[74]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall74 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall74>(taken[74]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ShlConst(int rhs)
  void generate_ShlConst(int rhs) override {
    if (taken[75]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall75 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall75>(taken[75]);
      call(this, rhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Exp(int lhs)
  void generate_Exp(int lhs) override {
    if (taken[76]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall76 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall76>(taken[76]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Mul(int lhs)
  void generate_Mul(int lhs) override {
    if (taken[77]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall77 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall77>(taken[77]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Div(int lhs)
  void generate_Div(int lhs) override {
    if (taken[78]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall78 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall78>(taken[78]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Mod(int lhs)
  void generate_Mod(int lhs) override {
    if (taken[79]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall79 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall79>(taken[79]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Sub(int lhs)
  void generate_Sub(int lhs) override {
    if (taken[80]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall80 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall80>(taken[80]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_As(int lhs)
  void generate_As(int lhs) override {
    if (taken[81]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall81 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall81>(taken[81]);
      call(this, lhs, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallValue(int name, int
  //      argc, int argv)
  void generate_CallValue(int name, int argc, int argv) override {
    if (taken[82]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall82 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall82>(taken[82]);
      call(this, name, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallWithReceiver(int name,
  //      int thisObject, int argc, int argv)
  void generate_CallWithReceiver(
      int name,
      int thisObject,
      int argc,
      int argv) override {
    if (taken[83]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall83 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall83>(taken[83]);
      call(this, name, thisObject, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallProperty(int name, int
  //      base, int argc, int argv)
  void generate_CallProperty(
      int name,
      int base,
      int argc,
      int argv) override {
    if (taken[84]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall84 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall84>(taken[84]);
      call(this, name, base, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallPropertyLookup(int
  //      lookupIndex, int base, int argc, int argv)
  void generate_CallPropertyLookup(
      int lookupIndex,
      int base,
      int argc,
      int argv) override {
    if (taken[85]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall85 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall85>(taken[85]);
      call(this, lookupIndex, base, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallName(int name, int
  //      argc, int argv)
  void generate_CallName(int name, int argc, int argv) override {
    if (taken[86]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall86 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall86>(taken[86]);
      call(this, name, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallPossiblyDirectEval(int
  //      argc, int argv)
  void generate_CallPossiblyDirectEval(int argc, int argv) override {
    if (taken[87]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall87 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall87>(taken[87]);
      call(this, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallGlobalLookup(int index,
  //      int argc, int argv)
  void generate_CallGlobalLookup(int index, int argc, int argv) override {
    if (taken[88]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall88 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall88>(taken[88]);
      call(this, index, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void
  //      QV4::Moth::ByteCodeHandler::generate_CallQmlContextPropertyLookup
  //      (int index, int argc, int argv)
  void generate_CallQmlContextPropertyLookup(
      int index,
      int argc,
      int argv) override {
    if (taken[89]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall89 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall89>(taken[89]);
      call(this, index, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CallWithSpread(int func,
  //      int thisObject, int argc, int argv)
  void generate_CallWithSpread(
      int func,
      int thisObject,
      int argc,
      int argv) override {
    if (taken[90]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall90 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall90>(taken[90]);
      call(this, func, thisObject, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Construct(int func, int
  //      argc, int argv)
  void generate_Construct(int func, int argc, int argv) override {
    if (taken[91]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall91 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall91>(taken[91]);
      call(this, func, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ConstructWithSpread(int
  //      func, int argc, int argv)
  void generate_ConstructWithSpread(int func, int argc, int argv) override {
    if (taken[92]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall92 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall92>(taken[92]);
      call(this, func, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_SetUnwindHandler(int
  //      offset)
  void generate_SetUnwindHandler(int offset) override {
    if (taken[93]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall93 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall93>(taken[93]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UnwindDispatch()
  void generate_UnwindDispatch() override {
    if (taken[94]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall94 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall94>(taken[94]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_UnwindToLabel(int level,
  //      int offset)
  void generate_UnwindToLabel(int level, int offset) override {
    if (taken[95]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall95 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall95>(taken[95]);
      call(this, level, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DeadTemporalZoneCheck(int
  //      name)
  void generate_DeadTemporalZoneCheck(int name) override {
    if (taken[96]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall96 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall96>(taken[96]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ThrowException()
  void generate_ThrowException() override {
    if (taken[97]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall97 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall97>(taken[97]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_GetException()
  void generate_GetException() override {
    if (taken[98]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall98 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall98>(taken[98]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_SetException()
  void generate_SetException() override {
    if (taken[99]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall99 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall99>(taken[99]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CreateCallContext()
  void generate_CreateCallContext() override {
    if (taken[100]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall100 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall100>(taken[100]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PushCatchContext(int index,
  //      int name)
  void generate_PushCatchContext(int index, int name) override {
    if (taken[101]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall101 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall101>(taken[101]);
      call(this, index, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PushWithContext()
  void generate_PushWithContext() override {
    if (taken[102]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall102 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall102>(taken[102]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PushBlockContext(int index)
  void generate_PushBlockContext(int index) override {
    if (taken[103]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall103 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall103>(taken[103]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CloneBlockContext()
  void generate_CloneBlockContext() override {
    if (taken[104]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall104 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall104>(taken[104]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PopContext()
  void generate_PopContext() override {
    if (taken[105]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall105 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall105>(taken[105]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_GetIterator(int iterator)
  void generate_GetIterator(int iterator) override {
    if (taken[106]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall106 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall106>(taken[106]);
      call(this, iterator, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_IteratorNext(int value, int
  //      offset)
  void generate_IteratorNext(int value, int offset) override {
    if (taken[107]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall107 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall107>(taken[107]);
      call(this, value, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_IteratorClose()
  void generate_IteratorClose() override {
    if (taken[108]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall108 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall108>(taken[108]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DestructureRestElement()
  void generate_DestructureRestElement() override {
    if (taken[109]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall109 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall109>(taken[109]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DeleteProperty(int base,
  //      int index)
  void generate_DeleteProperty(int base, int index) override {
    if (taken[110]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall110 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall110>(taken[110]);
      call(this, base, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DeleteName(int name)
  void generate_DeleteName(int name) override {
    if (taken[111]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall111 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall111>(taken[111]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_TypeofName(int name)
  void generate_TypeofName(int name) override {
    if (taken[112]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall112 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall112>(taken[112]);
      call(this, name, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_TypeofValue()
  void generate_TypeofValue() override {
    if (taken[113]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall113 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall113>(taken[113]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DeclareVar(int varName, int
  //      isDeletable)
  void generate_DeclareVar(int varName, int isDeletable) override {
    if (taken[114]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall114 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall114>(taken[114]);
      call(this, varName, isDeletable, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DefineArray(int argc, int
  //      args)
  void generate_DefineArray(int argc, int args) override {
    if (taken[115]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall115 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall115>(taken[115]);
      call(this, argc, args, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_DefineObjectLiteral(int
  //      internalClassId, int argc, int args)
  void generate_DefineObjectLiteral(
      int internalClassId,
      int argc,
      int args) override {
    if (taken[116]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall116 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall116>(taken[116]);
      call(this, internalClassId, argc, args, &handled);
      if (handled) return;
    }
  }

  //  void
  //      QV4::Moth::ByteCodeHandler::generate_CreateMappedArgumentsObject(
  //      )
  void generate_CreateMappedArgumentsObject() override {
    if (taken[117]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall117 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall117>(taken[117]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void
  //      QV4::Moth::ByteCodeHandler::generate_CreateUnmappedArgumentsObjec
  //      t()
  void generate_CreateUnmappedArgumentsObject() override {
    if (taken[118]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall118 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall118>(taken[118]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CreateRestParameter(int
  //      argIndex)
  void generate_CreateRestParameter(int argIndex) override {
    if (taken[119]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall119 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall119>(taken[119]);
      call(this, argIndex, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Yield()
  void generate_Yield() override {
    if (taken[120]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall120 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall120>(taken[120]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_YieldStar()
  void generate_YieldStar() override {
    if (taken[121]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall121 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall121>(taken[121]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Resume(int offset)
  void generate_Resume(int offset) override {
    if (taken[122]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall122 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall122>(taken[122]);
      call(this, offset, &handled);
      if (handled) return;
    }
  }

  //  void
  //      QV4::Moth::ByteCodeHandler::generate_IteratorNextForYieldStar(int
  //      iterator, int object, int offset)
  void generate_IteratorNextForYieldStar(
      int iterator,
      int object,
      int offset) override {
    if (taken[123]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall123 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall123>(taken[123]);
      call(this, iterator, object, offset, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_CreateClass(int classIndex,
  //      int heritage, int computedNames)
  void generate_CreateClass(
      int classIndex,
      int heritage,
      int computedNames) override {
    if (taken[124]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall124 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall124>(taken[124]);
      call(this, classIndex, heritage, computedNames, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_LoadSuperConstructor()
  void generate_LoadSuperConstructor() override {
    if (taken[125]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall125 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall125>(taken[125]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PushScriptContext(int
  //      index)
  void generate_PushScriptContext(int index) override {
    if (taken[126]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall126 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall126>(taken[126]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_PopScriptContext()
  void generate_PopScriptContext() override {
    if (taken[127]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall127 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall127>(taken[127]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_InitializeBlockDeadTemporal
  //      Zone(int firstReg, int count)
  void generate_InitializeBlockDeadTemporalZone(
      int firstReg,
      int count) override {
    if (taken[128]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall128 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall128>(taken[128]);
      call(this, firstReg, count, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_ThrowOnNullOrUndefined()
  void generate_ThrowOnNullOrUndefined() override {
    if (taken[129]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall129 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall129>(taken[129]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_GetTemplateObject(int
  //      index)
  void generate_GetTemplateObject(int index) override {
    if (taken[130]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall130 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall130>(taken[130]);
      call(this, index, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_TailCall(int func, int
  //      thisObject, int argc, int argv)
  void generate_TailCall(
      int func,
      int thisObject,
      int argc,
      int argv) override {
    if (taken[131]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall131 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall131>(taken[131]);
      call(this, func, thisObject, argc, argv, &handled);
      if (handled) return;
    }
  }

  //  void QV4::Moth::ByteCodeHandler::generate_Debug()
  void generate_Debug() override {
    if (taken[132]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall132 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall132>(taken[132]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  Verdict
  //      QV4::Moth::ByteCodeHandler::startInstruction(Moth::Instr::Type
  //      instr)
  QV4::Moth::ByteCodeHandler::Verdict startInstruction(
      QV4::Moth::Instr::Type instr) override {
    if (taken[133]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall133 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall133>(taken[133]);
      int given = call(this, static_cast<int>(instr), &handled);
      if (handled) return static_cast<QV4::Moth::ByteCodeHandler::Verdict>(given);
    }
    return QV4::Moth::ByteCodeHandler::Verdict();
  }

  //  void QV4::Moth::ByteCodeHandler::endInstruction(Moth::Instr::Type
  //      instr)
  void endInstruction(QV4::Moth::Instr::Type instr) override {
    if (taken[134]) {
      int handled = 0;
      CuteQV4_Moth_ByteCodeHandlerCall134 call = reinterpret_cast<CuteQV4_Moth_ByteCodeHandlerCall134>(taken[134]);
      call(this, static_cast<int>(instr), &handled);
      if (handled) return;
    }
  }
};

//  QV4::Moth::ByteCodeHandler::~ByteCodeHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandlerD1Ev(
    QV4::Moth::ByteCodeHandler *self) {
  delete self;
}

//  void QV4::Moth::ByteCodeHandler::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler5resetEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->reset();
}

//  int QV4::Moth::ByteCodeHandler::currentInstructionOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth15ByteCodeHandler24currentInstructionOffsetEv(
    const QV4::Moth::ByteCodeHandler *self) {
  return self->currentInstructionOffset();
}

//  int QV4::Moth::ByteCodeHandler::nextInstructionOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth15ByteCodeHandler21nextInstructionOffsetEv(
    const QV4::Moth::ByteCodeHandler *self) {
  return self->nextInstructionOffset();
}

//  int QV4::Moth::ByteCodeHandler::absoluteOffset(int relativeOffset) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK3QV44Moth15ByteCodeHandler14absoluteOffsetEi(
    const QV4::Moth::ByteCodeHandler *self,
    int relativeOffset) {
  return self->absoluteOffset(relativeOffset);
}

//  void QV4::Moth::ByteCodeHandler::generate_Ret()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_RetEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_Ret();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadConst(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_LoadConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_LoadConst(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadZero()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_LoadZeroEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadZero();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadTrue()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_LoadTrueEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadTrue();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadFalse()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_LoadFalseEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadFalse();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadNull()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_LoadNullEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadNull();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadUndefined()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler22generate_LoadUndefinedEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadUndefined();
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadInt(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler16generate_LoadIntEi(
    QV4::Moth::ByteCodeHandler *self,
    int value) {
  self->generate_LoadInt(value);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadRuntimeString(int stringId)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_LoadRuntimeStringEi(
    QV4::Moth::ByteCodeHandler *self,
    int stringId) {
  self->generate_LoadRuntimeString(stringId);
}

//  void QV4::Moth::ByteCodeHandler::generate_MoveConst(int constIndex, int
//      destTemp)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_MoveConstEii(
    QV4::Moth::ByteCodeHandler *self,
    int constIndex,
    int destTemp) {
  self->generate_MoveConst(constIndex, destTemp);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadReg(int reg)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler16generate_LoadRegEi(
    QV4::Moth::ByteCodeHandler *self,
    int reg) {
  self->generate_LoadReg(reg);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreReg(int reg)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_StoreRegEi(
    QV4::Moth::ByteCodeHandler *self,
    int reg) {
  self->generate_StoreReg(reg);
}

//  void QV4::Moth::ByteCodeHandler::generate_MoveReg(int srcReg, int
//      destReg)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler16generate_MoveRegEii(
    QV4::Moth::ByteCodeHandler *self,
    int srcReg,
    int destReg) {
  self->generate_MoveReg(srcReg, destReg);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadImport(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_LoadImportEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_LoadImport(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadLocal(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_LoadLocalEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_LoadLocal(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreLocal(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_StoreLocalEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_StoreLocal(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadScopedLocal(int scope, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler24generate_LoadScopedLocalEii(
    QV4::Moth::ByteCodeHandler *self,
    int scope,
    int index) {
  self->generate_LoadScopedLocal(scope, index);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreScopedLocal(int scope, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_StoreScopedLocalEii(
    QV4::Moth::ByteCodeHandler *self,
    int scope,
    int index) {
  self->generate_StoreScopedLocal(scope, index);
}

//  void QV4::Moth::ByteCodeHandler::generate_MoveRegExp(int regExpId, int
//      destReg)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_MoveRegExpEii(
    QV4::Moth::ByteCodeHandler *self,
    int regExpId,
    int destReg) {
  self->generate_MoveRegExp(regExpId, destReg);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadClosure(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_LoadClosureEi(
    QV4::Moth::ByteCodeHandler *self,
    int value) {
  self->generate_LoadClosure(value);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadName(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_LoadNameEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_LoadName(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadGlobalLookup(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_LoadGlobalLookupEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_LoadGlobalLookup(index);
}

//  void
//      QV4::Moth::ByteCodeHandler::generate_LoadQmlContextPropertyLookup(int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler37generate_LoadQmlContextPropertyLookupEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_LoadQmlContextPropertyLookup(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreNameSloppy(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler24generate_StoreNameSloppyEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_StoreNameSloppy(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreNameStrict(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler24generate_StoreNameStrictEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_StoreNameStrict(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadElement(int base)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_LoadElementEi(
    QV4::Moth::ByteCodeHandler *self,
    int base) {
  self->generate_LoadElement(base);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreElement(int base, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_StoreElementEii(
    QV4::Moth::ByteCodeHandler *self,
    int base,
    int index) {
  self->generate_StoreElement(base, index);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadProperty(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_LoadPropertyEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_LoadProperty(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadOptionalProperty(int name,
//      int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler29generate_LoadOptionalPropertyEii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int offset) {
  self->generate_LoadOptionalProperty(name, offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_GetLookup(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_GetLookupEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_GetLookup(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_GetOptionalLookup(int index,
//      int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_GetOptionalLookupEii(
    QV4::Moth::ByteCodeHandler *self,
    int index,
    int offset) {
  self->generate_GetOptionalLookup(index, offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreProperty(int name, int
//      base)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler22generate_StorePropertyEii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int base) {
  self->generate_StoreProperty(name, base);
}

//  void QV4::Moth::ByteCodeHandler::generate_SetLookup(int index, int base)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_SetLookupEii(
    QV4::Moth::ByteCodeHandler *self,
    int index,
    int base) {
  self->generate_SetLookup(index, base);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadSuperProperty(int property)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_LoadSuperPropertyEi(
    QV4::Moth::ByteCodeHandler *self,
    int property) {
  self->generate_LoadSuperProperty(property);
}

//  void QV4::Moth::ByteCodeHandler::generate_StoreSuperProperty(int
//      property)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler27generate_StoreSuperPropertyEi(
    QV4::Moth::ByteCodeHandler *self,
    int property) {
  self->generate_StoreSuperProperty(property);
}

//  void QV4::Moth::ByteCodeHandler::generate_ConvertThisToObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler28generate_ConvertThisToObjectEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_ConvertThisToObject();
}

//  void QV4::Moth::ByteCodeHandler::generate_ToObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_ToObjectEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_ToObject();
}

//  void QV4::Moth::ByteCodeHandler::generate_Jump(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler13generate_JumpEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_Jump(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_JumpTrue(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_JumpTrueEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_JumpTrue(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_JumpFalse(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_JumpFalseEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_JumpFalse(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_JumpNoException(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler24generate_JumpNoExceptionEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_JumpNoException(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_JumpNotUndefined(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_JumpNotUndefinedEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_JumpNotUndefined(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_CheckException()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_CheckExceptionEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CheckException();
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpEqNull()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_CmpEqNullEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CmpEqNull();
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpNeNull()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_CmpNeNullEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CmpNeNull();
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpEqInt(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_CmpEqIntEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpEqInt(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpNeInt(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_CmpNeIntEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpNeInt(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpEq(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpEqEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpEq(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpNe(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpNeEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpNe(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpGt(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpGtEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpGt(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpGe(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpGeEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpGe(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpLt(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpLtEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpLt(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpLe(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpLeEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpLe(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpStrictEqual(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_CmpStrictEqualEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpStrictEqual(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpStrictNotEqual(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_CmpStrictNotEqualEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpStrictNotEqual(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpIn(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_CmpInEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpIn(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CmpInstanceOf(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler22generate_CmpInstanceOfEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_CmpInstanceOf(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_UNot()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler13generate_UNotEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_UNot();
}

//  void QV4::Moth::ByteCodeHandler::generate_UPlus()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_UPlusEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_UPlus();
}

//  void QV4::Moth::ByteCodeHandler::generate_UMinus()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler15generate_UMinusEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_UMinus();
}

//  void QV4::Moth::ByteCodeHandler::generate_UCompl()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler15generate_UComplEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_UCompl();
}

//  void QV4::Moth::ByteCodeHandler::generate_Increment()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_IncrementEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_Increment();
}

//  void QV4::Moth::ByteCodeHandler::generate_Decrement()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_DecrementEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_Decrement();
}

//  void QV4::Moth::ByteCodeHandler::generate_Add(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_AddEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Add(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitAnd(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler15generate_BitAndEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_BitAnd(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitOr(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_BitOrEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_BitOr(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitXor(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler15generate_BitXorEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_BitXor(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_UShr(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler13generate_UShrEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_UShr(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Shr(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_ShrEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Shr(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Shl(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_ShlEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Shl(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitAndConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_BitAndConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_BitAndConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitOrConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_BitOrConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_BitOrConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_BitXorConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_BitXorConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_BitXorConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_UShrConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_UShrConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_UShrConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_ShrConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_ShrConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_ShrConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_ShlConst(int rhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_ShlConstEi(
    QV4::Moth::ByteCodeHandler *self,
    int rhs) {
  self->generate_ShlConst(rhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Exp(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_ExpEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Exp(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Mul(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_MulEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Mul(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Div(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_DivEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Div(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Mod(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_ModEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Mod(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_Sub(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler12generate_SubEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_Sub(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_As(int lhs)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler11generate_AsEi(
    QV4::Moth::ByteCodeHandler *self,
    int lhs) {
  self->generate_As(lhs);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallValue(int name, int argc,
//      int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_CallValueEiii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int argc,
    int argv) {
  self->generate_CallValue(name, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallWithReceiver(int name, int
//      thisObject, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_CallWithReceiverEiiii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int thisObject,
    int argc,
    int argv) {
  self->generate_CallWithReceiver(name, thisObject, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallProperty(int name, int
//      base, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_CallPropertyEiiii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int base,
    int argc,
    int argv) {
  self->generate_CallProperty(name, base, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallPropertyLookup(int
//      lookupIndex, int base, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler27generate_CallPropertyLookupEiiii(
    QV4::Moth::ByteCodeHandler *self,
    int lookupIndex,
    int base,
    int argc,
    int argv) {
  self->generate_CallPropertyLookup(lookupIndex, base, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallName(int name, int argc,
//      int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_CallNameEiii(
    QV4::Moth::ByteCodeHandler *self,
    int name,
    int argc,
    int argv) {
  self->generate_CallName(name, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallPossiblyDirectEval(int
//      argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler31generate_CallPossiblyDirectEvalEii(
    QV4::Moth::ByteCodeHandler *self,
    int argc,
    int argv) {
  self->generate_CallPossiblyDirectEval(argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallGlobalLookup(int index, int
//      argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_CallGlobalLookupEiii(
    QV4::Moth::ByteCodeHandler *self,
    int index,
    int argc,
    int argv) {
  self->generate_CallGlobalLookup(index, argc, argv);
}

//  void
//      QV4::Moth::ByteCodeHandler::generate_CallQmlContextPropertyLookup(int
//      index, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler37generate_CallQmlContextPropertyLookupEiii(
    QV4::Moth::ByteCodeHandler *self,
    int index,
    int argc,
    int argv) {
  self->generate_CallQmlContextPropertyLookup(index, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_CallWithSpread(int func, int
//      thisObject, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_CallWithSpreadEiiii(
    QV4::Moth::ByteCodeHandler *self,
    int func,
    int thisObject,
    int argc,
    int argv) {
  self->generate_CallWithSpread(func, thisObject, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_Construct(int func, int argc,
//      int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_ConstructEiii(
    QV4::Moth::ByteCodeHandler *self,
    int func,
    int argc,
    int argv) {
  self->generate_Construct(func, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_ConstructWithSpread(int func,
//      int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler28generate_ConstructWithSpreadEiii(
    QV4::Moth::ByteCodeHandler *self,
    int func,
    int argc,
    int argv) {
  self->generate_ConstructWithSpread(func, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_SetUnwindHandler(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_SetUnwindHandlerEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_SetUnwindHandler(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_UnwindDispatch()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_UnwindDispatchEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_UnwindDispatch();
}

//  void QV4::Moth::ByteCodeHandler::generate_UnwindToLabel(int level, int
//      offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler22generate_UnwindToLabelEii(
    QV4::Moth::ByteCodeHandler *self,
    int level,
    int offset) {
  self->generate_UnwindToLabel(level, offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_DeadTemporalZoneCheck(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler30generate_DeadTemporalZoneCheckEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_DeadTemporalZoneCheck(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_ThrowException()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_ThrowExceptionEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_ThrowException();
}

//  void QV4::Moth::ByteCodeHandler::generate_GetException()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_GetExceptionEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_GetException();
}

//  void QV4::Moth::ByteCodeHandler::generate_SetException()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_SetExceptionEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_SetException();
}

//  void QV4::Moth::ByteCodeHandler::generate_CreateCallContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_CreateCallContextEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CreateCallContext();
}

//  void QV4::Moth::ByteCodeHandler::generate_PushCatchContext(int index, int
//      name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_PushCatchContextEii(
    QV4::Moth::ByteCodeHandler *self,
    int index,
    int name) {
  self->generate_PushCatchContext(index, name);
}

//  void QV4::Moth::ByteCodeHandler::generate_PushWithContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler24generate_PushWithContextEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_PushWithContext();
}

//  void QV4::Moth::ByteCodeHandler::generate_PushBlockContext(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_PushBlockContextEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_PushBlockContext(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_CloneBlockContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_CloneBlockContextEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CloneBlockContext();
}

//  void QV4::Moth::ByteCodeHandler::generate_PopContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_PopContextEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_PopContext();
}

//  void QV4::Moth::ByteCodeHandler::generate_GetIterator(int iterator)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_GetIteratorEi(
    QV4::Moth::ByteCodeHandler *self,
    int iterator) {
  self->generate_GetIterator(iterator);
}

//  void QV4::Moth::ByteCodeHandler::generate_IteratorNext(int value, int
//      offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler21generate_IteratorNextEii(
    QV4::Moth::ByteCodeHandler *self,
    int value,
    int offset) {
  self->generate_IteratorNext(value, offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_IteratorClose()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler22generate_IteratorCloseEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_IteratorClose();
}

//  void QV4::Moth::ByteCodeHandler::generate_DestructureRestElement()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler31generate_DestructureRestElementEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_DestructureRestElement();
}

//  void QV4::Moth::ByteCodeHandler::generate_DeleteProperty(int base, int
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler23generate_DeletePropertyEii(
    QV4::Moth::ByteCodeHandler *self,
    int base,
    int index) {
  self->generate_DeleteProperty(base, index);
}

//  void QV4::Moth::ByteCodeHandler::generate_DeleteName(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_DeleteNameEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_DeleteName(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_TypeofName(int name)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_TypeofNameEi(
    QV4::Moth::ByteCodeHandler *self,
    int name) {
  self->generate_TypeofName(name);
}

//  void QV4::Moth::ByteCodeHandler::generate_TypeofValue()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_TypeofValueEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_TypeofValue();
}

//  void QV4::Moth::ByteCodeHandler::generate_DeclareVar(int varName, int
//      isDeletable)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler19generate_DeclareVarEii(
    QV4::Moth::ByteCodeHandler *self,
    int varName,
    int isDeletable) {
  self->generate_DeclareVar(varName, isDeletable);
}

//  void QV4::Moth::ByteCodeHandler::generate_DefineArray(int argc, int args)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_DefineArrayEii(
    QV4::Moth::ByteCodeHandler *self,
    int argc,
    int args) {
  self->generate_DefineArray(argc, args);
}

//  void QV4::Moth::ByteCodeHandler::generate_DefineObjectLiteral(int
//      internalClassId, int argc, int args)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler28generate_DefineObjectLiteralEiii(
    QV4::Moth::ByteCodeHandler *self,
    int internalClassId,
    int argc,
    int args) {
  self->generate_DefineObjectLiteral(internalClassId, argc, args);
}

//  void QV4::Moth::ByteCodeHandler::generate_CreateMappedArgumentsObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler36generate_CreateMappedArgumentsObjectEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CreateMappedArgumentsObject();
}

//  void QV4::Moth::ByteCodeHandler::generate_CreateUnmappedArgumentsObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler38generate_CreateUnmappedArgumentsObjectEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_CreateUnmappedArgumentsObject();
}

//  void QV4::Moth::ByteCodeHandler::generate_CreateRestParameter(int
//      argIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler28generate_CreateRestParameterEi(
    QV4::Moth::ByteCodeHandler *self,
    int argIndex) {
  self->generate_CreateRestParameter(argIndex);
}

//  void QV4::Moth::ByteCodeHandler::generate_Yield()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_YieldEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_Yield();
}

//  void QV4::Moth::ByteCodeHandler::generate_YieldStar()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler18generate_YieldStarEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_YieldStar();
}

//  void QV4::Moth::ByteCodeHandler::generate_Resume(int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler15generate_ResumeEi(
    QV4::Moth::ByteCodeHandler *self,
    int offset) {
  self->generate_Resume(offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_IteratorNextForYieldStar(int
//      iterator, int object, int offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler33generate_IteratorNextForYieldStarEiii(
    QV4::Moth::ByteCodeHandler *self,
    int iterator,
    int object,
    int offset) {
  self->generate_IteratorNextForYieldStar(iterator, object, offset);
}

//  void QV4::Moth::ByteCodeHandler::generate_CreateClass(int classIndex, int
//      heritage, int computedNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler20generate_CreateClassEiii(
    QV4::Moth::ByteCodeHandler *self,
    int classIndex,
    int heritage,
    int computedNames) {
  self->generate_CreateClass(classIndex, heritage, computedNames);
}

//  void QV4::Moth::ByteCodeHandler::generate_LoadSuperConstructor()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler29generate_LoadSuperConstructorEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_LoadSuperConstructor();
}

//  void QV4::Moth::ByteCodeHandler::generate_PushScriptContext(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_PushScriptContextEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_PushScriptContext(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_PopScriptContext()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler25generate_PopScriptContextEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_PopScriptContext();
}

//  void
//      QV4::Moth::ByteCodeHandler::generate_InitializeBlockDeadTemporalZone(
//      int firstReg, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler40generate_InitializeBlockDeadTemporalZoneEii(
    QV4::Moth::ByteCodeHandler *self,
    int firstReg,
    int count) {
  self->generate_InitializeBlockDeadTemporalZone(firstReg, count);
}

//  void QV4::Moth::ByteCodeHandler::generate_ThrowOnNullOrUndefined()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler31generate_ThrowOnNullOrUndefinedEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_ThrowOnNullOrUndefined();
}

//  void QV4::Moth::ByteCodeHandler::generate_GetTemplateObject(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler26generate_GetTemplateObjectEi(
    QV4::Moth::ByteCodeHandler *self,
    int index) {
  self->generate_GetTemplateObject(index);
}

//  void QV4::Moth::ByteCodeHandler::generate_TailCall(int func, int
//      thisObject, int argc, int argv)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler17generate_TailCallEiiii(
    QV4::Moth::ByteCodeHandler *self,
    int func,
    int thisObject,
    int argc,
    int argv) {
  self->generate_TailCall(func, thisObject, argc, argv);
}

//  void QV4::Moth::ByteCodeHandler::generate_Debug()
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14generate_DebugEv(
    QV4::Moth::ByteCodeHandler *self) {
  self->generate_Debug();
}

//  Verdict QV4::Moth::ByteCodeHandler::startInstruction(Moth::Instr::Type
//      instr)
extern "C" Q_DECL_EXPORT
QV4::Moth::ByteCodeHandler::Verdict ritual_ZN3QV44Moth15ByteCodeHandler16startInstructionENS0_5Instr4TypeE(
    QV4::Moth::ByteCodeHandler *self,
    QV4::Moth::Instr::Type instr) {
  return self->startInstruction(instr);
}

//  void QV4::Moth::ByteCodeHandler::endInstruction(Moth::Instr::Type instr)
extern "C" Q_DECL_EXPORT
void ritual_ZN3QV44Moth15ByteCodeHandler14endInstructionENS0_5Instr4TypeE(
    QV4::Moth::ByteCodeHandler *self,
    QV4::Moth::Instr::Type instr) {
  self->endInstruction(instr);
}

//  a Python function taken by a CuteQV4_Moth_ByteCodeHandler, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QV4_Moth_ByteCodeHandler(
    QV4::Moth::ByteCodeHandler *self,
    const char *key,
    void *call) {
  return static_cast<CuteQV4_Moth_ByteCodeHandler *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member int QV4::Moth::ByteCodeHandler::_currentOffset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth15ByteCodeHandler14_currentOffset(
    QV4::Moth::ByteCodeHandler *self) {
  return self->_currentOffset;
}

//  writes the data member int QV4::Moth::ByteCodeHandler::_currentOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth15ByteCodeHandler14_currentOffset(
    QV4::Moth::ByteCodeHandler *self,
    int value) {
  self->_currentOffset = value;
}

//  reads the data member int QV4::Moth::ByteCodeHandler::_nextOffset
extern "C" Q_DECL_EXPORT
int ritual_get_3QV44Moth15ByteCodeHandler11_nextOffset(
    QV4::Moth::ByteCodeHandler *self) {
  return self->_nextOffset;
}

//  writes the data member int QV4::Moth::ByteCodeHandler::_nextOffset
extern "C" Q_DECL_EXPORT
void ritual_set_3QV44Moth15ByteCodeHandler11_nextOffset(
    QV4::Moth::ByteCodeHandler *self,
    int value) {
  self->_nextOffset = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QV4::Moth::ByteCodeHandler::ByteCodeHandler()
extern "C" Q_DECL_EXPORT
QV4::Moth::ByteCodeHandler *ritual_ZN3QV44Moth15ByteCodeHandlerC1Ev() {
  return new CuteQV4_Moth_ByteCodeHandler();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QV4::Moth::ByteCodeHandler, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QV4_Moth_ByteCodeHandler() {
  return new QMetaType(QMetaType::fromType<QV4::Moth::ByteCodeHandler>());
}
