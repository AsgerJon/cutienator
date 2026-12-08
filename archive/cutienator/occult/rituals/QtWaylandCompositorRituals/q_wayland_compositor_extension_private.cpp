//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandcompositorextension_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandcompositorextension.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandcompositorextension_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QWaylandCompositorExtensionPrivate that Python can take functions over in. Every QWaylandCompositorExtensionPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandCompositorExtensionPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandCompositorExtensionPrivate : public QWaylandCompositorExtensionPrivate {
public:
  using QWaylandCompositorExtensionPrivate::QWaylandCompositorExtensionPrivate;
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
      CuteQWaylandCompositorExtensionPrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandCompositorExtensionPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandCompositorExtension *QWaylandCompositorExtensionPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtension *ritual_ZN34QWaylandCompositorExtensionPrivate6q_funcEv(
    QWaylandCompositorExtensionPrivate *self) {
  return self->q_func();
}

//  const QWaylandCompositorExtension
//      *QWaylandCompositorExtensionPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandCompositorExtension *ritual_ZNK34QWaylandCompositorExtensionPrivate6q_funcEv(
    const QWaylandCompositorExtensionPrivate *self) {
  return self->q_func();
}

//  QWaylandCompositorExtensionPrivate::QWaylandCompositorExtensionPrivate()
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtensionPrivate *ritual_ZN34QWaylandCompositorExtensionPrivateC1Ev() {
  return new CuteQWaylandCompositorExtensionPrivate();
}

//  QWaylandCompositorExtensionPrivate
//      *QWaylandCompositorExtensionPrivate::get(QWaylandCompositorExtension
//      *extension)
extern "C" Q_DECL_EXPORT
QWaylandCompositorExtensionPrivate *ritual_ZN34QWaylandCompositorExtensionPrivate3getEP27QWaylandCompositorExtension(
    QWaylandCompositorExtension *extension) {
  return QWaylandCompositorExtensionPrivate::get(extension);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QWaylandObject *
//      QWaylandCompositorExtensionPrivate::extension_container
extern "C" Q_DECL_EXPORT
QWaylandObject *ritual_get_34QWaylandCompositorExtensionPrivate19extension_container(
    QWaylandCompositorExtensionPrivate *self) {
  return self->extension_container;
}

//  writes the data member QWaylandObject *
//      QWaylandCompositorExtensionPrivate::extension_container
extern "C" Q_DECL_EXPORT
void ritual_set_34QWaylandCompositorExtensionPrivate19extension_container(
    QWaylandCompositorExtensionPrivate *self,
    QWaylandObject *value) {
  self->extension_container = value;
}

//  reads the data member bool
//      QWaylandCompositorExtensionPrivate::initialized
extern "C" Q_DECL_EXPORT
bool ritual_get_34QWaylandCompositorExtensionPrivate11initialized(
    QWaylandCompositorExtensionPrivate *self) {
  return self->initialized;
}

//  writes the data member bool
//      QWaylandCompositorExtensionPrivate::initialized
extern "C" Q_DECL_EXPORT
void ritual_set_34QWaylandCompositorExtensionPrivate11initialized(
    QWaylandCompositorExtensionPrivate *self,
    bool value) {
  self->initialized = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWaylandCompositorExtensionPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandCompositorExtensionPrivate(
    QWaylandCompositorExtensionPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandCompositorExtensionPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandCompositorExtensionPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandCompositorExtensionPrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandCompositorExtensionPrivate>());
}
