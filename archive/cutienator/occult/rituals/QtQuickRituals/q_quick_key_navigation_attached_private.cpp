//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitem_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickKeyNavigationAttachedPrivate that Python can take functions over in. Every QQuickKeyNavigationAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickKeyNavigationAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickKeyNavigationAttachedPrivate : public QQuickKeyNavigationAttachedPrivate {
public:
  using QQuickKeyNavigationAttachedPrivate::QQuickKeyNavigationAttachedPrivate;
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
      CuteQQuickKeyNavigationAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickKeyNavigationAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickKeyNavigationAttachedPrivate::QQuickKeyNavigationAttachedPrivate()
extern "C" Q_DECL_EXPORT
QQuickKeyNavigationAttachedPrivate *ritual_ZN34QQuickKeyNavigationAttachedPrivateC1Ev() {
  return new CuteQQuickKeyNavigationAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::leftSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate7leftSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->leftSet;
}

//  writes the data member bool QQuickKeyNavigationAttachedPrivate::leftSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate7leftSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->leftSet = value;
}

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::rightSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate8rightSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->rightSet;
}

//  writes the data member bool QQuickKeyNavigationAttachedPrivate::rightSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate8rightSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->rightSet = value;
}

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::upSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate5upSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->upSet;
}

//  writes the data member bool QQuickKeyNavigationAttachedPrivate::upSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate5upSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->upSet = value;
}

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::downSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate7downSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->downSet;
}

//  writes the data member bool QQuickKeyNavigationAttachedPrivate::downSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate7downSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->downSet = value;
}

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::tabSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate6tabSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->tabSet;
}

//  writes the data member bool QQuickKeyNavigationAttachedPrivate::tabSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate6tabSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->tabSet = value;
}

//  reads the data member bool QQuickKeyNavigationAttachedPrivate::backtabSet
extern "C" Q_DECL_EXPORT
bool ritual_get_34QQuickKeyNavigationAttachedPrivate10backtabSet(
    QQuickKeyNavigationAttachedPrivate *self) {
  return self->backtabSet;
}

//  writes the data member bool
//      QQuickKeyNavigationAttachedPrivate::backtabSet
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate10backtabSet(
    QQuickKeyNavigationAttachedPrivate *self,
    bool value) {
  self->backtabSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/qquickitem.h>

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::left
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate4left(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->left).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::left
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate4left(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->left = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::right
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate5right(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->right).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::right
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate5right(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->right = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::up
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate2up(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->up).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::up
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate2up(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->up = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::down
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate4down(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->down).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::down
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate4down(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->down = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::tab
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate3tab(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->tab).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::tab
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate3tab(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->tab = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::backtab
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_34QQuickKeyNavigationAttachedPrivate7backtab(
    QQuickKeyNavigationAttachedPrivate *self) {
  return (self->backtab).data();
}

//  writes the data member QPointer<QQuickItem>
//      QQuickKeyNavigationAttachedPrivate::backtab
extern "C" Q_DECL_EXPORT
void ritual_set_34QQuickKeyNavigationAttachedPrivate7backtab(
    QQuickKeyNavigationAttachedPrivate *self,
    QQuickItem *value) {
  self->backtab = QPointer<QQuickItem>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickKeyNavigationAttachedPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickKeyNavigationAttachedPrivate(
    QQuickKeyNavigationAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickKeyNavigationAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickKeyNavigationAttachedPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickKeyNavigationAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickKeyNavigationAttachedPrivate>());
}
