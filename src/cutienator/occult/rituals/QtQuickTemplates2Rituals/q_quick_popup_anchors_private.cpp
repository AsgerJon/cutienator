//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickpopupanchors_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickpopupanchors_p.h>
#include <QtQuickTemplates2/private/qquickpopupanchors_p_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickPopupAnchorsPrivate that Python can take functions over in. Every QQuickPopupAnchorsPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPopupAnchorsPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickPopupAnchorsPrivate : public QQuickPopupAnchorsPrivate {
public:
  using QQuickPopupAnchorsPrivate::QQuickPopupAnchorsPrivate;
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
      CuteQQuickPopupAnchorsPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickPopupAnchorsPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPopupAnchors *ritual_ZN25QQuickPopupAnchorsPrivate6q_funcEv(
    QQuickPopupAnchorsPrivate *self) {
  return self->q_func();
}

//  const QQuickPopupAnchors *QQuickPopupAnchorsPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPopupAnchors *ritual_ZNK25QQuickPopupAnchorsPrivate6q_funcEv(
    const QQuickPopupAnchorsPrivate *self) {
  return self->q_func();
}

//  QQuickPopupAnchorsPrivate
//      *QQuickPopupAnchorsPrivate::get(QQuickPopupAnchors *popupAnchors)
extern "C" Q_DECL_EXPORT
QQuickPopupAnchorsPrivate *ritual_ZN25QQuickPopupAnchorsPrivate3getEP18QQuickPopupAnchors(
    QQuickPopupAnchors *popupAnchors) {
  return QQuickPopupAnchorsPrivate::get(popupAnchors);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickPopupAnchorsPrivate::QQuickPopupAnchorsPrivate()
extern "C" Q_DECL_EXPORT
QQuickPopupAnchorsPrivate *ritual_ZN25QQuickPopupAnchorsPrivateC1Ev() {
  return new CuteQQuickPopupAnchorsPrivate();
}

//  reads the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
extern "C" Q_DECL_EXPORT
QQuickPopup *ritual_get_25QQuickPopupAnchorsPrivate5popup(
    QQuickPopupAnchorsPrivate *self) {
  return self->popup;
}

//  writes the data member QQuickPopup * QQuickPopupAnchorsPrivate::popup
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickPopupAnchorsPrivate5popup(
    QQuickPopupAnchorsPrivate *self,
    QQuickPopup *value) {
  self->popup = value;
}

//  reads the data member QQuickItem * QQuickPopupAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickPopupAnchorsPrivate8centerIn(
    QQuickPopupAnchorsPrivate *self) {
  return self->centerIn;
}

//  writes the data member QQuickItem * QQuickPopupAnchorsPrivate::centerIn
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickPopupAnchorsPrivate8centerIn(
    QQuickPopupAnchorsPrivate *self,
    QQuickItem *value) {
  self->centerIn = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickPopupAnchorsPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPopupAnchorsPrivate(
    QQuickPopupAnchorsPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPopupAnchorsPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickPopupAnchorsPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPopupAnchorsPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPopupAnchorsPrivate>());
}
