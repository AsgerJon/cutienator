//  Written by dev_tooling.RitualGenerator from the records of QtWaylandCompo
//  sitor/6.12.0/QtWaylandCompositor/private/qwaylandkeymap_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWaylandCompositor/private/qtwaylandcompositorglobal_p.h>
#include <QtWaylandCompositor/qwaylandkeymap.h>
#include <QtWaylandCompositor/QtWaylandCompositor>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWaylandCompositor/private/qwaylandkeymap_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QWaylandKeymapPrivate that Python can take functions over in. Every QWaylandKeymapPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQWaylandKeymapPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQWaylandKeymapPrivate : public QWaylandKeymapPrivate {
public:
  using QWaylandKeymapPrivate::QWaylandKeymapPrivate;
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
      CuteQWaylandKeymapPrivateCall0 cuteCall = reinterpret_cast<CuteQWaylandKeymapPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QWaylandKeymap *QWaylandKeymapPrivate::q_func()
extern "C" Q_DECL_EXPORT
QWaylandKeymap *ritual_ZN21QWaylandKeymapPrivate6q_funcEv(
    QWaylandKeymapPrivate *self) {
  return self->q_func();
}

//  const QWaylandKeymap *QWaylandKeymapPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QWaylandKeymap *ritual_ZNK21QWaylandKeymapPrivate6q_funcEv(
    const QWaylandKeymapPrivate *self) {
  return self->q_func();
}

//  QWaylandKeymapPrivate::QWaylandKeymapPrivate(const QString &layout, const
//      QString &variant, const QString &options, const QString &model, const
//      QString &rules)
extern "C" Q_DECL_EXPORT
QWaylandKeymapPrivate *ritual_ZN21QWaylandKeymapPrivateC1ERK7QStringS2_S2_S2_S2_(
    const QString *layout,
    const QString *variant,
    const QString *options,
    const QString *model,
    const QString *rules) {
  return new CuteQWaylandKeymapPrivate(
      *layout,
      *variant,
      *options,
      *model,
      *rules);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QWaylandKeymapPrivate::m_layout
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate8m_layout(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_layout);
}

//  writes the data member QString QWaylandKeymapPrivate::m_layout
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate8m_layout(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_layout = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_variant
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate9m_variant(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_variant);
}

//  writes the data member QString QWaylandKeymapPrivate::m_variant
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate9m_variant(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_variant = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_options
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate9m_options(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_options);
}

//  writes the data member QString QWaylandKeymapPrivate::m_options
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate9m_options(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_options = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_rules
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate7m_rules(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_rules);
}

//  writes the data member QString QWaylandKeymapPrivate::m_rules
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate7m_rules(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_rules = *value;
}

//  reads the data member QString QWaylandKeymapPrivate::m_model
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QWaylandKeymapPrivate7m_model(
    QWaylandKeymapPrivate *self) {
  return new QString(self->m_model);
}

//  writes the data member QString QWaylandKeymapPrivate::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_21QWaylandKeymapPrivate7m_model(
    QWaylandKeymapPrivate *self,
    const QString *value) {
  self->m_model = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQWaylandKeymapPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWaylandKeymapPrivate(
    QWaylandKeymapPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWaylandKeymapPrivate *>(self)->take(key, call);
}

//  the QMetaType of QWaylandKeymapPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWaylandKeymapPrivate() {
  return new QMetaType(QMetaType::fromType<QWaylandKeymapPrivate>());
}
