//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qrendercapabilities_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qrendercapabilities_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A Qt3DRender::QRenderCapabilitiesPrivate that Python can take functions over in. Every Qt3DRender::QRenderCapabilitiesPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QRenderCapabilitiesPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QRenderCapabilitiesPrivate : public Qt3DRender::QRenderCapabilitiesPrivate {
public:
  using Qt3DRender::QRenderCapabilitiesPrivate::QRenderCapabilitiesPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DRender_QRenderCapabilitiesPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DRender_QRenderCapabilitiesPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QRenderCapabilitiesPrivate::QRenderCapabilitiesPrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCapabilitiesPrivate *ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivateC1Ev() {
  return new CuteQt3DRender_QRenderCapabilitiesPrivate();
}

//  QRenderCapabilities *Qt3DRender::QRenderCapabilitiesPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCapabilities *ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivate6q_funcEv(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->q_func();
}

//  const QRenderCapabilities
//      *Qt3DRender::QRenderCapabilitiesPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderCapabilities *ritual_ZNK10Qt3DRender26QRenderCapabilitiesPrivate6q_funcEv(
    const Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->q_func();
}

//  const QRenderCapabilitiesPrivate
//      *Qt3DRender::QRenderCapabilitiesPrivate::get(const
//      QRenderCapabilities *q)
extern "C" Q_DECL_EXPORT
const Qt3DRender::QRenderCapabilitiesPrivate *ritual_ZN10Qt3DRender26QRenderCapabilitiesPrivate3getEPKNS_19QRenderCapabilitiesE(
    const Qt3DRender::QRenderCapabilities *q) {
  return Qt3DRender::QRenderCapabilitiesPrivate::get(q);
}

//  QString Qt3DRender::QRenderCapabilitiesPrivate::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10Qt3DRender26QRenderCapabilitiesPrivate8toStringEv(
    const Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return new QString(self->toString());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  reads the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_valid
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate7m_valid(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_valid;
}

//  writes the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_valid
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate7m_valid(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    bool value) {
  self->m_valid = value;
}

//  reads the data member QRenderCapabilities::API
//      Qt3DRender::QRenderCapabilitiesPrivate::m_api
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCapabilities::API ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate5m_api(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_api;
}

//  writes the data member QRenderCapabilities::API
//      Qt3DRender::QRenderCapabilitiesPrivate::m_api
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate5m_api(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    Qt3DRender::QRenderCapabilities::API value) {
  self->m_api = value;
}

//  reads the data member QRenderCapabilities::Profile
//      Qt3DRender::QRenderCapabilitiesPrivate::m_profile
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderCapabilities::Profile ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate9m_profile(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_profile;
}

//  writes the data member QRenderCapabilities::Profile
//      Qt3DRender::QRenderCapabilitiesPrivate::m_profile
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate9m_profile(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    Qt3DRender::QRenderCapabilities::Profile value) {
  self->m_profile = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_majorVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_majorVersion;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_majorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_majorVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_majorVersion = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_minorVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_minorVersion;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_minorVersion
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_minorVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_minorVersion = value;
}

//  reads the data member QStringList
//      Qt3DRender::QRenderCapabilitiesPrivate::m_extensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_extensions(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return &self->m_extensions;
}

//  writes the data member QStringList
//      Qt3DRender::QRenderCapabilitiesPrivate::m_extensions
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_extensions(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const QList<QString> *value) {
  self->m_extensions = *value;
}

//  reads the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_vendor
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate8m_vendor(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return new QString(self->m_vendor);
}

//  writes the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_vendor
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate8m_vendor(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const QString *value) {
  self->m_vendor = *value;
}

//  reads the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_renderer
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate10m_renderer(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return new QString(self->m_renderer);
}

//  writes the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate10m_renderer(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const QString *value) {
  self->m_renderer = *value;
}

//  reads the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_version
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate9m_version(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return new QString(self->m_version);
}

//  writes the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_version
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate9m_version(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const QString *value) {
  self->m_version = *value;
}

//  reads the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion
extern "C" Q_DECL_EXPORT
QString *ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_glslVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return new QString(self->m_glslVersion);
}

//  writes the data member QString
//      Qt3DRender::QRenderCapabilitiesPrivate::m_glslVersion
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_glslVersion(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const QString *value) {
  self->m_glslVersion = *value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxSamples(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxSamples;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSamples
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxSamples(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxSamples = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxTextureSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxTextureSize;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxTextureSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxTextureSize = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxTextureUnits(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxTextureUnits;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureUnits
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxTextureUnits(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxTextureUnits = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate18m_maxTextureLayers(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxTextureLayers;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxTextureLayers
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate18m_maxTextureLayers(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxTextureLayers = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_supportsUBO(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_supportsUBO;
}

//  writes the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsUBO
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_supportsUBO(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    bool value) {
  self->m_supportsUBO = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxUBOSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxUBOSize;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate12m_maxUBOSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxUBOSize = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxUBOBindings(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxUBOBindings;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxUBOBindings
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_maxUBOBindings(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxUBOBindings = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate14m_supportsSSBO(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_supportsSSBO;
}

//  writes the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsSSBO
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate14m_supportsSSBO(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    bool value) {
  self->m_supportsSSBO = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate13m_maxSSBOSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxSSBOSize;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate13m_maxSSBOSize(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxSSBOSize = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxSSBOBindings(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxSSBOBindings;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxSSBOBindings
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate17m_maxSSBOBindings(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxSSBOBindings = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate20m_supportsImageStore(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_supportsImageStore;
}

//  writes the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportsImageStore
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate20m_supportsImageStore(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    bool value) {
  self->m_supportsImageStore = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate15m_maxImageUnits(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxImageUnits;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxImageUnits
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate15m_maxImageUnits(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxImageUnits = value;
}

//  reads the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate16m_supportCompute(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_supportCompute;
}

//  writes the data member bool
//      Qt3DRender::QRenderCapabilitiesPrivate::m_supportCompute
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate16m_supportCompute(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    bool value) {
  self->m_supportCompute = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate23m_maxComputeInvocations(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxComputeInvocations;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeInvocations
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate23m_maxComputeInvocations(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxComputeInvocations = value;
}

//  reads the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeSharedMemorySize
extern "C" Q_DECL_EXPORT
int ritual_get_10Qt3DRender26QRenderCapabilitiesPrivate28m_maxComputeSharedMemorySize(
    Qt3DRender::QRenderCapabilitiesPrivate *self) {
  return self->m_maxComputeSharedMemorySize;
}

//  writes the data member int
//      Qt3DRender::QRenderCapabilitiesPrivate::m_maxComputeSharedMemorySize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender26QRenderCapabilitiesPrivate28m_maxComputeSharedMemorySize(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    int value) {
  self->m_maxComputeSharedMemorySize = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DRender_QRenderCapabilitiesPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QRenderCapabilitiesPrivate(
    Qt3DRender::QRenderCapabilitiesPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QRenderCapabilitiesPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DRender::QRenderCapabilitiesPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QRenderCapabilitiesPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QRenderCapabilitiesPrivate>());
}
