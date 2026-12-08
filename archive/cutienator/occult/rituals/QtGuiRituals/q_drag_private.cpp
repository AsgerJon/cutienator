//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qdnd_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qdnd_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QDragPrivate that Python can take functions over in. Every QDragPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQDragPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQDragPrivate : public QDragPrivate {
public:
  using QDragPrivate::QDragPrivate;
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
      CuteQDragPrivateCall0 cuteCall = reinterpret_cast<CuteQDragPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QDragPrivate::QDragPrivate()
extern "C" Q_DECL_EXPORT
QDragPrivate *ritual_ZN12QDragPrivateC1Ev() {
  return new CuteQDragPrivate();
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#include <QtGui/qpixmap.h>
#include <QtCore/qpoint.h>

//  reads the data member QObject * QDragPrivate::source
extern "C" Q_DECL_EXPORT
QObject *ritual_get_12QDragPrivate6source(QDragPrivate *self) {
  return self->source;
}

//  writes the data member QObject * QDragPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate6source(QDragPrivate *self, QObject *value) {
  self->source = value;
}

//  reads the data member QObject * QDragPrivate::target
extern "C" Q_DECL_EXPORT
QObject *ritual_get_12QDragPrivate6target(QDragPrivate *self) {
  return self->target;
}

//  writes the data member QObject * QDragPrivate::target
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate6target(QDragPrivate *self, QObject *value) {
  self->target = value;
}

//  reads the data member QMimeData * QDragPrivate::data
extern "C" Q_DECL_EXPORT
QMimeData *ritual_get_12QDragPrivate4data(QDragPrivate *self) {
  return self->data;
}

//  writes the data member QMimeData * QDragPrivate::data
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate4data(QDragPrivate *self, QMimeData *value) {
  self->data = value;
}

//  reads the data member QPixmap QDragPrivate::pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_12QDragPrivate6pixmap(QDragPrivate *self) {
  return &self->pixmap;
}

//  writes the data member QPixmap QDragPrivate::pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate6pixmap(
    QDragPrivate *self,
    const QPixmap *value) {
  self->pixmap = *value;
}

//  reads the data member QPoint QDragPrivate::hotspot
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_12QDragPrivate7hotspot(QDragPrivate *self) {
  return &self->hotspot;
}

//  writes the data member QPoint QDragPrivate::hotspot
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate7hotspot(
    QDragPrivate *self,
    const QPoint *value) {
  self->hotspot = *value;
}

//  reads the data member Qt::DropAction QDragPrivate::executed_action
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_get_12QDragPrivate15executed_action(
    QDragPrivate *self) {
  return self->executed_action;
}

//  writes the data member Qt::DropAction QDragPrivate::executed_action
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate15executed_action(
    QDragPrivate *self,
    Qt::DropAction value) {
  self->executed_action = value;
}

//  reads the data member Qt::DropActions QDragPrivate::supported_actions
extern "C" Q_DECL_EXPORT
int ritual_get_12QDragPrivate17supported_actions(QDragPrivate *self) {
  return static_cast<int>(self->supported_actions.toInt());
}

//  writes the data member Qt::DropActions QDragPrivate::supported_actions
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate17supported_actions(
    QDragPrivate *self,
    int value) {
  self->supported_actions = QFlags<Qt::DropAction>::fromInt(value);
}

//  reads the data member Qt::DropAction QDragPrivate::default_action
extern "C" Q_DECL_EXPORT
Qt::DropAction ritual_get_12QDragPrivate14default_action(
    QDragPrivate *self) {
  return self->default_action;
}

//  writes the data member Qt::DropAction QDragPrivate::default_action
extern "C" Q_DECL_EXPORT
void ritual_set_12QDragPrivate14default_action(
    QDragPrivate *self,
    Qt::DropAction value) {
  self->default_action = value;
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)

//  a Python function taken by a CuteQDragPrivate, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDragPrivate(
    QDragPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDragPrivate *>(self)->take(key, call);
}

//  the QMetaType of QDragPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDragPrivate() {
  return new QMetaType(QMetaType::fromType<QDragPrivate>());
}

#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(draganddrop)
