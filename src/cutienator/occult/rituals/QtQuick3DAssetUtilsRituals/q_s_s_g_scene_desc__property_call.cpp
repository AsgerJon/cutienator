//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DAssetUtils/private/qtquick3dassetutilsglobal_p.h>
#include <QtQuick3DAssetUtils/QtQuick3DAssetUtils>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DAssetUtils/private/qssgscenedesc_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <cstring>

//  A QSSGSceneDesc::PropertyCall that Python can take functions over in. Every QSSGSceneDesc::PropertyCall
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSSGSceneDesc_PropertyCallCall0)(const void *, QQuick3DObject *, const char *, const void *, int *);
typedef bool (*CuteQSSGSceneDesc_PropertyCallCall1)(const void *, QQuick3DObject *, const char *, const QVariant *, int *);
typedef bool (*CuteQSSGSceneDesc_PropertyCallCall2)(const void *, const QQuick3DObject *, const void **, int *);
class CuteQSSGSceneDesc_PropertyCall : public QSSGSceneDesc::PropertyCall {
public:
  using QSSGSceneDesc::PropertyCall::PropertyCall;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcPKv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcRK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK13QSSGSceneDesc12PropertyCall3getERK14QQuick3DObjectPPKv")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char
  //      *a1, const void *a2)
  bool set(QQuick3DObject &a0, const char *a1, const void *a2) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSSGSceneDesc_PropertyCallCall0 cuteCall = reinterpret_cast<CuteQSSGSceneDesc_PropertyCallCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &a0, a1, a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char
  //      *a1, const QVariant &a2)
  bool set(QQuick3DObject &a0, const char *a1, const QVariant &a2) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSSGSceneDesc_PropertyCallCall1 cuteCall = reinterpret_cast<CuteQSSGSceneDesc_PropertyCallCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &a0, a1, &a2, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &a0, const
  //      void **a1) const
  bool get(const QQuick3DObject &a0, const void **a1) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSSGSceneDesc_PropertyCallCall2 cuteCall = reinterpret_cast<CuteQSSGSceneDesc_PropertyCallCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
};

//  QSSGSceneDesc::PropertyCall::~PropertyCall()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSSGSceneDesc12PropertyCallD1Ev(
    QSSGSceneDesc::PropertyCall *self) {
  delete self;
}

//  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char *a1,
//      const void *a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcPKv(
    QSSGSceneDesc::PropertyCall *self,
    QQuick3DObject *a0,
    const char *a1,
    const void *a2) {
  return self->set(*a0, a1, a2);
}

//  bool QSSGSceneDesc::PropertyCall::set(QQuick3DObject &a0, const char *a1,
//      const QVariant &a2)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QSSGSceneDesc12PropertyCall3setER14QQuick3DObjectPKcRK8QVariant(
    QSSGSceneDesc::PropertyCall *self,
    QQuick3DObject *a0,
    const char *a1,
    const QVariant *a2) {
  return self->set(*a0, a1, *a2);
}

//  bool QSSGSceneDesc::PropertyCall::get(const QQuick3DObject &a0, const
//      void **a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QSSGSceneDesc12PropertyCall3getERK14QQuick3DObjectPPKv(
    const QSSGSceneDesc::PropertyCall *self,
    const QQuick3DObject *a0,
    const void **a1) {
  return self->get(*a0, a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QSSGSceneDesc::PropertyCall::PropertyCall()
extern "C" Q_DECL_EXPORT
QSSGSceneDesc::PropertyCall *ritual_ZN13QSSGSceneDesc12PropertyCallC1Ev() {
  return new CuteQSSGSceneDesc_PropertyCall();
}

//  a Python function taken by a CuteQSSGSceneDesc_PropertyCall, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSSGSceneDesc_PropertyCall(
    QSSGSceneDesc::PropertyCall *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSSGSceneDesc_PropertyCall *>(self)->take(key, call);
}

//  the QMetaType of QSSGSceneDesc::PropertyCall, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSceneDesc_PropertyCall() {
  return new QMetaType(QMetaType::fromType<QSSGSceneDesc::PropertyCall>());
}
