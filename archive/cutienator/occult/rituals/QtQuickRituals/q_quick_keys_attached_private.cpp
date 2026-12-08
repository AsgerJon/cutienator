//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitem_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QQuickKeysAttachedPrivate that Python can take functions over in. Every QQuickKeysAttachedPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickKeysAttachedPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickKeysAttachedPrivate : public QQuickKeysAttachedPrivate {
public:
  using QQuickKeysAttachedPrivate::QQuickKeysAttachedPrivate;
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
      CuteQQuickKeysAttachedPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickKeysAttachedPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickKeysAttachedPrivate::QQuickKeysAttachedPrivate()
extern "C" Q_DECL_EXPORT
QQuickKeysAttachedPrivate *ritual_ZN25QQuickKeysAttachedPrivateC1Ev() {
  return new CuteQQuickKeysAttachedPrivate();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/qquickitem.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQuickKeysAttachedPrivate::inPress
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate7inPress(
    QQuickKeysAttachedPrivate *self) {
  return self->inPress;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inPress
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7inPress(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inPress = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::inRelease
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate9inRelease(
    QQuickKeysAttachedPrivate *self) {
  return self->inRelease;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inRelease
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate9inRelease(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inRelease = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::inIM
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate4inIM(
    QQuickKeysAttachedPrivate *self) {
  return self->inIM;
}

//  writes the data member bool QQuickKeysAttachedPrivate::inIM
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate4inIM(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->inIM = value;
}

//  reads the data member bool QQuickKeysAttachedPrivate::enabled
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickKeysAttachedPrivate7enabled(
    QQuickKeysAttachedPrivate *self) {
  return self->enabled;
}

//  writes the data member bool QQuickKeysAttachedPrivate::enabled
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7enabled(
    QQuickKeysAttachedPrivate *self,
    bool value) {
  self->enabled = value;
}

//  reads the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickKeysAttachedPrivate7imeItem(
    QQuickKeysAttachedPrivate *self) {
  return self->imeItem;
}

//  writes the data member QQuickItem * QQuickKeysAttachedPrivate::imeItem
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7imeItem(
    QQuickKeysAttachedPrivate *self,
    QQuickItem *value) {
  self->imeItem = value;
}

//  reads the data member QList<QQuickItem *>
//      QQuickKeysAttachedPrivate::targets
extern "C" Q_DECL_EXPORT
QList<QQuickItem *> *ritual_get_25QQuickKeysAttachedPrivate7targets(
    QQuickKeysAttachedPrivate *self) {
  return &self->targets;
}

//  writes the data member QList<QQuickItem *>
//      QQuickKeysAttachedPrivate::targets
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate7targets(
    QQuickKeysAttachedPrivate *self,
    const QList<QQuickItem *> *value) {
  self->targets = *value;
}

//  reads the data member QQuickItem * QQuickKeysAttachedPrivate::item
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_25QQuickKeysAttachedPrivate4item(
    QQuickKeysAttachedPrivate *self) {
  return self->item;
}

//  writes the data member QQuickItem * QQuickKeysAttachedPrivate::item
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickKeysAttachedPrivate4item(
    QQuickKeysAttachedPrivate *self,
    QQuickItem *value) {
  self->item = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQQuickKeysAttachedPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickKeysAttachedPrivate(
    QQuickKeysAttachedPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickKeysAttachedPrivate *>(self)->take(key, call);
}

//  the QMetaType of QQuickKeysAttachedPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickKeysAttachedPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickKeysAttachedPrivate>());
}
