//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadercodegenera
//  tor_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrendershadercodegenerator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qbytearray.h>
#include <cstring>
#include <QtCore/QByteArray>

//  A QSSGStageGeneratorBase that Python can take functions over in. Every QSSGStageGeneratorBase
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSSGStageGeneratorBaseCall0)(const void *, int, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall1)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall2)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall3)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall4)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall5)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall6)(const void *, const QByteArray *, const QByteArray *, quint32, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall7)(const void *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall8)(const void *, const QByteArray *, const QByteArray *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall9)(const void *, const QByteArray *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall10)(const void *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall11)(const void *, int *);
typedef void (*CuteQSSGStageGeneratorBaseCall12)(const void *, int *);
class CuteQSSGStageGeneratorBase : public QSSGStageGeneratorBase {
public:
  using QSSGStageGeneratorBase::QSSGStageGeneratorBase;
  CuteQSSGStageGeneratorBase(const QSSGStageGeneratorBase & other) : QSSGStageGeneratorBase(other) {}
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShaderGeneratorStageE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArrayS2_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArrayS2_")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByteArrayS2_")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByteArrayS2_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArrayS2_")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByteArrayS2_j")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QByteArrayS2_")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK10QByteArrayS2_S2_")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase6appendERK10QByteArray")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv")) {
      taken[12] = call;
      return true;
    }
    return false;
  }

  //  void QSSGStageGeneratorBase::begin(QSSGShaderGeneratorStageFlags
  //      inEnabledStages)
  void begin(QSSGShaderGeneratorStageFlags inEnabledStages) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall0 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall0>(taken[0]);
      call(this, static_cast<int>(inEnabledStages.toInt()), &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::begin(inEnabledStages);
  }

  //  void QSSGStageGeneratorBase::addIncoming(const QByteArray &name,
  //      const QByteArray &type)
  void addIncoming(const QByteArray &name, const QByteArray &type) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall1 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall1>(taken[1]);
      call(this, &name, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addIncoming(name, type);
  }

  //  void QSSGStageGeneratorBase::addOutgoing(const QByteArray &name,
  //      const QByteArray &type)
  void addOutgoing(const QByteArray &name, const QByteArray &type) override {
    if (taken[2]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall2 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall2>(taken[2]);
      call(this, &name, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addOutgoing(name, type);
  }

  //  void QSSGStageGeneratorBase::addFlatIncoming(const QByteArray &name,
  //      const QByteArray &type)
  void addFlatIncoming(
      const QByteArray &name,
      const QByteArray &type) override {
    if (taken[3]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall3 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall3>(taken[3]);
      call(this, &name, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addFlatIncoming(name, type);
  }

  //  void QSSGStageGeneratorBase::addFlatOutgoing(const QByteArray &name,
  //      const QByteArray &type)
  void addFlatOutgoing(
      const QByteArray &name,
      const QByteArray &type) override {
    if (taken[4]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall4 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall4>(taken[4]);
      call(this, &name, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addFlatOutgoing(name, type);
  }

  //  void QSSGStageGeneratorBase::addUniform(const QByteArray &name, const
  //      QByteArray &type)
  void addUniform(const QByteArray &name, const QByteArray &type) override {
    if (taken[5]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall5 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall5>(taken[5]);
      call(this, &name, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addUniform(name, type);
  }

  //  void QSSGStageGeneratorBase::addUniformArray(const QByteArray &name,
  //      const QByteArray &type, quint32 size)
  void addUniformArray(
      const QByteArray &name,
      const QByteArray &type,
      quint32 size) override {
    if (taken[6]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall6 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall6>(taken[6]);
      call(this, &name, &type, size, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addUniformArray(name, type, size);
  }

  //  void QSSGStageGeneratorBase::addConstantBuffer(const QByteArray
  //      &name, const QByteArray &layout)
  void addConstantBuffer(
      const QByteArray &name,
      const QByteArray &layout) override {
    if (taken[7]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall7 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall7>(taken[7]);
      call(this, &name, &layout, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addConstantBuffer(name, layout);
  }

  //  void QSSGStageGeneratorBase::addConstantBufferParam(const QByteArray
  //      &cbName, const QByteArray &paramName, const QByteArray &type)
  void addConstantBufferParam(
      const QByteArray &cbName,
      const QByteArray &paramName,
      const QByteArray &type) override {
    if (taken[8]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall8 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall8>(taken[8]);
      call(this, &cbName, &paramName, &type, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addConstantBufferParam(cbName, paramName, type);
  }

  //  void QSSGStageGeneratorBase::append(const QByteArray &data)
  void append(const QByteArray &data) override {
    if (taken[9]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall9 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall9>(taken[9]);
      call(this, &data, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::append(data);
  }

  //  void QSSGStageGeneratorBase::addShaderIncomingMap()
  void addShaderIncomingMap() override {
    if (taken[10]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall10 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall10>(taken[10]);
      call(this, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addShaderIncomingMap();
  }

  //  void QSSGStageGeneratorBase::addShaderUniformMap()
  void addShaderUniformMap() override {
    if (taken[11]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall11 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall11>(taken[11]);
      call(this, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addShaderUniformMap();
  }

  //  void QSSGStageGeneratorBase::addShaderOutgoingMap()
  void addShaderOutgoingMap() override {
    if (taken[12]) {
      int handled = 0;
      CuteQSSGStageGeneratorBaseCall12 call = reinterpret_cast<CuteQSSGStageGeneratorBaseCall12>(taken[12]);
      call(this, &handled);
      if (handled) return;
    }
    QSSGStageGeneratorBase::addShaderOutgoingMap();
  }
};

//  QSSGStageGeneratorBase::QSSGStageGeneratorBase(QSSGShaderGeneratorStage
//      inStage)
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase *ritual_ZN22QSSGStageGeneratorBaseC1E24QSSGShaderGeneratorStage(
    QSSGShaderGeneratorStage inStage) {
  return new CuteQSSGStageGeneratorBase(inStage);
}

//  QSSGStageGeneratorBase::~QSSGStageGeneratorBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBaseD1Ev(QSSGStageGeneratorBase *self) {
  delete self;
}

//  void QSSGStageGeneratorBase::begin(QSSGShaderGeneratorStageFlags
//      inEnabledStages)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShaderGeneratorStageE(
    QSSGStageGeneratorBase *self,
    int inEnabledStages) {
  self->begin(QFlags<QSSGShaderGeneratorStage>::fromInt(inEnabledStages));
}

//  void QSSGStageGeneratorBase::addIncoming(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->addIncoming(*name, *type);
}

//  void QSSGStageGeneratorBase::addOutgoing(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->addOutgoing(*name, *type);
}

//  void QSSGStageGeneratorBase::addFlatIncoming(const QByteArray &name,
//      const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->addFlatIncoming(*name, *type);
}

//  void QSSGStageGeneratorBase::addFlatOutgoing(const QByteArray &name,
//      const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->addFlatOutgoing(*name, *type);
}

//  void QSSGStageGeneratorBase::addUniform(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->addUniform(*name, *type);
}

//  void QSSGStageGeneratorBase::addUniformArray(const QByteArray &name,
//      const QByteArray &type, quint32 size)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByteArrayS2_j(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type,
    quint32 size) {
  self->addUniformArray(*name, *type, size);
}

//  void QSSGStageGeneratorBase::addConstantBuffer(const QByteArray &name,
//      const QByteArray &layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *layout) {
  self->addConstantBuffer(*name, *layout);
}

//  void QSSGStageGeneratorBase::addConstantBufferParam(const QByteArray
//      &cbName, const QByteArray &paramName, const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK10QByteArrayS2_S2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *cbName,
    const QByteArray *paramName,
    const QByteArray *type) {
  self->addConstantBufferParam(*cbName, *paramName, *type);
}

//  QSSGStageGeneratorBase &QSSGStageGeneratorBase::operator<<(const
//      QByteArray &data)
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase *ritual_ZN22QSSGStageGeneratorBaselsERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *data) {
  return &(self->operator<<(*data));
}

//  void QSSGStageGeneratorBase::append(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase6appendERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *data) {
  self->append(*data);
}

//  QSSGShaderGeneratorStage QSSGStageGeneratorBase::stage() const
extern "C" Q_DECL_EXPORT
QSSGShaderGeneratorStage ritual_ZNK22QSSGStageGeneratorBase5stageEv(
    const QSSGStageGeneratorBase *self) {
  return self->stage();
}

//  void QSSGStageGeneratorBase::addShaderPass2Marker(ShaderItemType
//      itemType)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase20addShaderPass2MarkerENS_14ShaderItemTypeE(
    QSSGStageGeneratorBase *self,
    QSSGStageGeneratorBase::ShaderItemType itemType) {
  self->addShaderPass2Marker(itemType);
}

//  void QSSGStageGeneratorBase::addShaderItemMap(ShaderItemType itemType,
//      const TStrTableStrMap &itemMap, ShaderItemMapFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase16addShaderItemMapENS_14ShaderItemTypeERK4QMapI10QByteArrayS2_E6QFlagsINS_17ShaderItemMapFlagEE(
    QSSGStageGeneratorBase *self,
    QSSGStageGeneratorBase::ShaderItemType itemType,
    const QSSGStageGeneratorBase::TStrTableStrMap *itemMap,
    int flags) {
  self->addShaderItemMap(
      itemType,
      *itemMap,
      QFlags<QSSGStageGeneratorBase::ShaderItemMapFlag>::fromInt(flags));
}

//  void QSSGStageGeneratorBase::addShaderIncomingMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv(
    QSSGStageGeneratorBase *self) {
  self->addShaderIncomingMap();
}

//  void QSSGStageGeneratorBase::addShaderUniformMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv(
    QSSGStageGeneratorBase *self) {
  self->addShaderUniformMap();
}

//  void QSSGStageGeneratorBase::addShaderOutgoingMap()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv(
    QSSGStageGeneratorBase *self) {
  self->addShaderOutgoingMap();
}

//  void QSSGStageGeneratorBase::addShaderConstantBufferItemMap(const
//      QByteArray &itemType, const TStrTableStrMap &cbMap,
//      TConstantBufferParamArray cbParamsArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase30addShaderConstantBufferItemMapERK10QByteArrayRK4QMapIS0_S0_E5QListISt4pairIS0_S8_IS0_S0_EEE(
    QSSGStageGeneratorBase *self,
    const QByteArray *itemType,
    const QSSGStageGeneratorBase::TStrTableStrMap *cbMap,
    const QSSGStageGeneratorBase::TConstantBufferParamArray *cbParamsArray) {
  self->addShaderConstantBufferItemMap(*itemType, *cbMap, *cbParamsArray);
}

//  void QSSGStageGeneratorBase::appendShaderCode()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase16appendShaderCodeEv(
    QSSGStageGeneratorBase *self) {
  self->appendShaderCode();
}

//  void QSSGStageGeneratorBase::addInclude(const QByteArray &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase10addIncludeERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *name) {
  self->addInclude(*name);
}

//  void QSSGStageGeneratorBase::buildShaderSourcePass1(QSSGShaderResourceMer
//      geContext *mergeContext)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase22buildShaderSourcePass1EP30QSSGShaderResourceMergeContext(
    QSSGStageGeneratorBase *self,
    QSSGShaderResourceMergeContext *mergeContext) {
  self->buildShaderSourcePass1(mergeContext);
}

//  QByteArray QSSGStageGeneratorBase::buildShaderSourcePass2(QSSGShaderResou
//      rceMergeContext *mergeContext)
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZN22QSSGStageGeneratorBase22buildShaderSourcePass2EP30QSSGShaderResourceMergeContext(
    QSSGStageGeneratorBase *self,
    QSSGShaderResourceMergeContext *mergeContext) {
  return new QByteArray(self->buildShaderSourcePass2(mergeContext));
}

//  void QSSGStageGeneratorBase::addFunction(const QByteArray &functionName)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase11addFunctionERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *functionName) {
  self->addFunction(*functionName);
}

//  void QSSGStageGeneratorBase::addDefinition(const QByteArray &name, const
//      QByteArray &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase13addDefinitionERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *value) {
  self->addDefinition(*name, *value);
}

//  void QSSGStageGeneratorBase::addTypeDeclaration(const QByteArray
//      &typeName, const QByteArray &snippet)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase18addTypeDeclarationERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *typeName,
    const QByteArray *snippet) {
  self->addTypeDeclaration(*typeName, *snippet);
}

//  void QSSGStageGeneratorBase::addPrefix(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QSSGStageGeneratorBase9addPrefixERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *data) {
  self->addPrefix(*data);
}

//  a Python function taken by a CuteQSSGStageGeneratorBase, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGStageGeneratorBase(
    QSSGStageGeneratorBase *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGStageGeneratorBase *>(self)->take(key, call);
}

//  void QSSGStageGeneratorBase::begin(QSSGShaderGeneratorStageFlags
//      inEnabledStages)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase5beginE6QFlagsI24QSSGShaderGeneratorStageE(
    QSSGStageGeneratorBase *self,
    int inEnabledStages) {
  self->QSSGStageGeneratorBase::begin(
      QFlags<QSSGShaderGeneratorStage>::fromInt(inEnabledStages));
}

//  void QSSGStageGeneratorBase::addIncoming(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase11addIncomingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addIncoming(*name, *type);
}

//  void QSSGStageGeneratorBase::addOutgoing(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase11addOutgoingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addOutgoing(*name, *type);
}

//  void QSSGStageGeneratorBase::addFlatIncoming(const QByteArray &name,
//      const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase15addFlatIncomingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addFlatIncoming(*name, *type);
}

//  void QSSGStageGeneratorBase::addFlatOutgoing(const QByteArray &name,
//      const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase15addFlatOutgoingERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addFlatOutgoing(*name, *type);
}

//  void QSSGStageGeneratorBase::addUniform(const QByteArray &name, const
//      QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase10addUniformERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addUniform(*name, *type);
}

//  void QSSGStageGeneratorBase::addUniformArray(const QByteArray &name,
//      const QByteArray &type, quint32 size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase15addUniformArrayERK10QByteArrayS2_j(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *type,
    quint32 size) {
  self->QSSGStageGeneratorBase::addUniformArray(*name, *type, size);
}

//  void QSSGStageGeneratorBase::addConstantBuffer(const QByteArray &name,
//      const QByteArray &layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase17addConstantBufferERK10QByteArrayS2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *name,
    const QByteArray *layout) {
  self->QSSGStageGeneratorBase::addConstantBuffer(*name, *layout);
}

//  void QSSGStageGeneratorBase::addConstantBufferParam(const QByteArray
//      &cbName, const QByteArray &paramName, const QByteArray &type)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase22addConstantBufferParamERK10QByteArrayS2_S2_(
    QSSGStageGeneratorBase *self,
    const QByteArray *cbName,
    const QByteArray *paramName,
    const QByteArray *type) {
  self->QSSGStageGeneratorBase::addConstantBufferParam(
      *cbName,
      *paramName,
      *type);
}

//  void QSSGStageGeneratorBase::append(const QByteArray &data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase6appendERK10QByteArray(
    QSSGStageGeneratorBase *self,
    const QByteArray *data) {
  self->QSSGStageGeneratorBase::append(*data);
}

//  void QSSGStageGeneratorBase::addShaderIncomingMap()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase20addShaderIncomingMapEv(
    QSSGStageGeneratorBase *self) {
  self->QSSGStageGeneratorBase::addShaderIncomingMap();
}

//  void QSSGStageGeneratorBase::addShaderUniformMap()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase19addShaderUniformMapEv(
    QSSGStageGeneratorBase *self) {
  self->QSSGStageGeneratorBase::addShaderUniformMap();
}

//  void QSSGStageGeneratorBase::addShaderOutgoingMap()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QSSGStageGeneratorBase20addShaderOutgoingMapEv(
    QSSGStageGeneratorBase *self) {
  self->QSSGStageGeneratorBase::addShaderOutgoingMap();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QSSGStageGeneratorBase::QSSGStageGeneratorBase(const
//      QSSGStageGeneratorBase &other)
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase *ritual_ZN22QSSGStageGeneratorBaseC1ERKS_(
    const QSSGStageGeneratorBase *other) {
  return new CuteQSSGStageGeneratorBase(*other);
}

//  reads the data member TStrTableStrMap *
//      QSSGStageGeneratorBase::m_outgoing
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase::TStrTableStrMap *ritual_get_22QSSGStageGeneratorBase10m_outgoing(
    QSSGStageGeneratorBase *self) {
  return self->m_outgoing;
}

//  writes the data member TStrTableStrMap *
//      QSSGStageGeneratorBase::m_outgoing
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase10m_outgoing(
    QSSGStageGeneratorBase *self,
    QSSGStageGeneratorBase::TStrTableStrMap *value) {
  self->m_outgoing = value;
}

//  reads the data member TStrTableStrMap *
//      QSSGStageGeneratorBase::m_flatOutgoing
extern "C" Q_DECL_EXPORT
QSSGStageGeneratorBase::TStrTableStrMap *ritual_get_22QSSGStageGeneratorBase14m_flatOutgoing(
    QSSGStageGeneratorBase *self) {
  return self->m_flatOutgoing;
}

//  writes the data member TStrTableStrMap *
//      QSSGStageGeneratorBase::m_flatOutgoing
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase14m_flatOutgoing(
    QSSGStageGeneratorBase *self,
    QSSGStageGeneratorBase::TStrTableStrMap *value) {
  self->m_flatOutgoing = value;
}

//  reads the data member QList<QByteArray>
//      QSSGStageGeneratorBase::m_prefixes
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_22QSSGStageGeneratorBase10m_prefixes(
    QSSGStageGeneratorBase *self) {
  return &self->m_prefixes;
}

//  writes the data member QList<QByteArray>
//      QSSGStageGeneratorBase::m_prefixes
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase10m_prefixes(
    QSSGStageGeneratorBase *self,
    const QList<QByteArray> *value) {
  self->m_prefixes = *value;
}

//  reads the data member QByteArray QSSGStageGeneratorBase::m_codeBuilder
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_22QSSGStageGeneratorBase13m_codeBuilder(
    QSSGStageGeneratorBase *self) {
  return &self->m_codeBuilder;
}

//  writes the data member QByteArray QSSGStageGeneratorBase::m_codeBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase13m_codeBuilder(
    QSSGStageGeneratorBase *self,
    const QByteArray *value) {
  self->m_codeBuilder = *value;
}

//  reads the data member QByteArray QSSGStageGeneratorBase::m_finalBuilder
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_22QSSGStageGeneratorBase14m_finalBuilder(
    QSSGStageGeneratorBase *self) {
  return &self->m_finalBuilder;
}

//  writes the data member QByteArray QSSGStageGeneratorBase::m_finalBuilder
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase14m_finalBuilder(
    QSSGStageGeneratorBase *self,
    const QByteArray *value) {
  self->m_finalBuilder = *value;
}

//  reads the data member QSSGShaderGeneratorStage
//      QSSGStageGeneratorBase::m_stage
extern "C" Q_DECL_EXPORT
QSSGShaderGeneratorStage ritual_get_22QSSGStageGeneratorBase7m_stage(
    QSSGStageGeneratorBase *self) {
  return self->m_stage;
}

//  writes the data member QSSGShaderGeneratorStage
//      QSSGStageGeneratorBase::m_stage
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase7m_stage(
    QSSGStageGeneratorBase *self,
    QSSGShaderGeneratorStage value) {
  self->m_stage = value;
}

//  reads the data member QSSGShaderGeneratorStageFlags
//      QSSGStageGeneratorBase::m_enabledStages
extern "C" Q_DECL_EXPORT
int ritual_get_22QSSGStageGeneratorBase15m_enabledStages(
    QSSGStageGeneratorBase *self) {
  return static_cast<int>(self->m_enabledStages.toInt());
}

//  writes the data member QSSGShaderGeneratorStageFlags
//      QSSGStageGeneratorBase::m_enabledStages
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase15m_enabledStages(
    QSSGStageGeneratorBase *self,
    int value) {
  self->m_enabledStages = QFlags<QSSGShaderGeneratorStage>::fromInt(value);
}

//  reads the data member QList<QByteArray>
//      QSSGStageGeneratorBase::m_addedFunctions
extern "C" Q_DECL_EXPORT
QList<QByteArray> *ritual_get_22QSSGStageGeneratorBase16m_addedFunctions(
    QSSGStageGeneratorBase *self) {
  return &self->m_addedFunctions;
}

//  writes the data member QList<QByteArray>
//      QSSGStageGeneratorBase::m_addedFunctions
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase16m_addedFunctions(
    QSSGStageGeneratorBase *self,
    const QList<QByteArray> *value) {
  self->m_addedFunctions = *value;
}

//  reads the data member QSSGShaderResourceMergeContext *
//      QSSGStageGeneratorBase::m_mergeContext
extern "C" Q_DECL_EXPORT
QSSGShaderResourceMergeContext *ritual_get_22QSSGStageGeneratorBase14m_mergeContext(
    QSSGStageGeneratorBase *self) {
  return self->m_mergeContext;
}

//  writes the data member QSSGShaderResourceMergeContext *
//      QSSGStageGeneratorBase::m_mergeContext
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase14m_mergeContext(
    QSSGStageGeneratorBase *self,
    QSSGShaderResourceMergeContext *value) {
  self->m_mergeContext = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member TStrTableStrMap QSSGStageGeneratorBase::m_incoming
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase10m_incoming(
    QSSGStageGeneratorBase *self) {
  return &self->m_incoming;
}

//  writes the data member TStrTableStrMap QSSGStageGeneratorBase::m_incoming
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase10m_incoming(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_incoming = *value;
}

//  reads the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_flatIncoming
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase14m_flatIncoming(
    QSSGStageGeneratorBase *self) {
  return &self->m_flatIncoming;
}

//  writes the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_flatIncoming
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase14m_flatIncoming(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_flatIncoming = *value;
}

//  reads the data member QSet<QByteArray> QSSGStageGeneratorBase::m_includes
extern "C" Q_DECL_EXPORT
QSet<QByteArray> *ritual_get_22QSSGStageGeneratorBase10m_includes(
    QSSGStageGeneratorBase *self) {
  return &self->m_includes;
}

//  writes the data member QSet<QByteArray>
//      QSSGStageGeneratorBase::m_includes
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase10m_includes(
    QSSGStageGeneratorBase *self,
    const QSet<QByteArray> *value) {
  self->m_includes = *value;
}

//  reads the data member TStrTableStrMap QSSGStageGeneratorBase::m_uniforms
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase10m_uniforms(
    QSSGStageGeneratorBase *self) {
  return &self->m_uniforms;
}

//  writes the data member TStrTableStrMap QSSGStageGeneratorBase::m_uniforms
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase10m_uniforms(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_uniforms = *value;
}

//  reads the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_constantBuffers
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase17m_constantBuffers(
    QSSGStageGeneratorBase *self) {
  return &self->m_constantBuffers;
}

//  writes the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_constantBuffers
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase17m_constantBuffers(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_constantBuffers = *value;
}

//  reads the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_addedTypeDeclarations
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase23m_addedTypeDeclarations(
    QSSGStageGeneratorBase *self) {
  return &self->m_addedTypeDeclarations;
}

//  writes the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_addedTypeDeclarations
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase23m_addedTypeDeclarations(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_addedTypeDeclarations = *value;
}

//  reads the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_addedDefinitions
extern "C" Q_DECL_EXPORT
QMap<QByteArray, QByteArray> *ritual_get_22QSSGStageGeneratorBase18m_addedDefinitions(
    QSSGStageGeneratorBase *self) {
  return &self->m_addedDefinitions;
}

//  writes the data member TStrTableStrMap
//      QSSGStageGeneratorBase::m_addedDefinitions
extern "C" Q_DECL_EXPORT
void ritual_set_22QSSGStageGeneratorBase18m_addedDefinitions(
    QSSGStageGeneratorBase *self,
    const QMap<QByteArray, QByteArray> *value) {
  self->m_addedDefinitions = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGStageGeneratorBase, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGStageGeneratorBase() {
  return new QMetaType(QMetaType::fromType<QSSGStageGeneratorBase>());
}
