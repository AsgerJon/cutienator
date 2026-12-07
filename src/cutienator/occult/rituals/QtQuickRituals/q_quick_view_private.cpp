//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickview_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickview.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickview_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qanystringview.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qpalette.h>
#include <cstring>

//  A QQuickViewPrivate that Python can take functions over in. Every QQuickViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickViewPrivateCall0)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickViewPrivateCall1)(const void *, QQuickPalette *, int *);
typedef void (*CuteQQuickViewPrivateCall2)(const void *, const QPalette *, int *);
typedef void (*CuteQQuickViewPrivateCall3)(const void *, int *);
typedef void (*CuteQQuickViewPrivateCall4)(const void *, int, int, int *);
typedef void (*CuteQQuickViewPrivateCall5)(const void *, QMouseEvent *, int *);
typedef void * (*CuteQQuickViewPrivateCall6)(const void *, int *);
typedef const QPalette * (*CuteQQuickViewPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickViewPrivateCall8)(const void *, bool, int *);
typedef const QRectF * (*CuteQQuickViewPrivateCall9)(const void *, const QRectF *, int *);
typedef bool (*CuteQQuickViewPrivateCall10)(const void *, int *);
typedef bool (*CuteQQuickViewPrivateCall11)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickViewPrivateCall12)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickViewPrivate : public QQuickViewPrivate {
public:
  using QQuickViewPrivate::QQuickViewPrivate;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickViewPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16clearFocusObjectEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate13eventReceiverEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate13windowPaletteEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate10setVisibleEb")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate30participatesInLastWindowClosedEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate14treatAsVisibleEv")) {
      taken[11] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickViewPrivate::itemGeometryChanged(QQuickItem *item,
  //      QQuickGeometryChange change, const QRectF &a2)
  void itemGeometryChanged(
      QQuickItem *item,
      QQuickGeometryChange change,
      const QRectF &a2) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickViewPrivateCall0 call = reinterpret_cast<CuteQQuickViewPrivateCall0>(taken[0]);
      call(this, item, &change, &a2, &handled);
      if (handled) return;
    }
    QQuickViewPrivate::itemGeometryChanged(item, change, a2);
  }

  //  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
  void setPalette(QQuickPalette *p) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickViewPrivateCall1 call = reinterpret_cast<CuteQQuickViewPrivateCall1>(taken[1]);
      call(this, p, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setPalette(p);
  }

  //  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
  //      &parentPalette)
  void updateChildrenPalettes(const QPalette &parentPalette) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickViewPrivateCall2 call = reinterpret_cast<CuteQQuickViewPrivateCall2>(taken[2]);
      call(this, &parentPalette, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::updateChildrenPalettes(parentPalette);
  }

  //  void QQuickWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickViewPrivateCall3 call = reinterpret_cast<CuteQQuickViewPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::clearFocusObject();
  }

  //  void QQuickWindowPrivate::setFocusToTarget(FocusTarget a0,
  //      Qt::FocusReason a1)
  void setFocusToTarget(
      QWindowPrivate::FocusTarget a0,
      Qt::FocusReason a1) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickViewPrivateCall4 call = reinterpret_cast<CuteQQuickViewPrivateCall4>(taken[4]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setFocusToTarget(a0, a1);
  }

  //  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
  //      *event)
  void maybeSynthesizeContextMenuEvent(QMouseEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickViewPrivateCall5 call = reinterpret_cast<CuteQQuickViewPrivateCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(event);
  }

  //  QWindow *QWindowPrivate::eventReceiver()
  QWindow *eventReceiver() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickViewPrivateCall6 call = reinterpret_cast<CuteQQuickViewPrivateCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickViewPrivateCall7 call = reinterpret_cast<CuteQQuickViewPrivateCall7>(taken[7]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickViewPrivateCall8 call = reinterpret_cast<CuteQQuickViewPrivateCall8>(taken[8]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
  //      const
  QRectF closestAcceptableGeometry(const QRectF &rect) const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickViewPrivateCall9 call = reinterpret_cast<CuteQQuickViewPrivateCall9>(taken[9]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickViewPrivateCall10 call = reinterpret_cast<CuteQQuickViewPrivateCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickViewPrivateCall11 call = reinterpret_cast<CuteQQuickViewPrivateCall11>(taken[11]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::treatAsVisible();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickViewPrivateCall12 call = reinterpret_cast<CuteQQuickViewPrivateCall12>(taken[12]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickView *QQuickViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickView *ritual_ZN17QQuickViewPrivate6q_funcEv(QQuickViewPrivate *self) {
  return self->q_func();
}

//  const QQuickView *QQuickViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickView *ritual_ZNK17QQuickViewPrivate6q_funcEv(
    const QQuickViewPrivate *self) {
  return self->q_func();
}

//  QQuickViewPrivate *QQuickViewPrivate::get(QQuickView *view)
extern "C" Q_DECL_EXPORT
QQuickViewPrivate *ritual_ZN17QQuickViewPrivate3getEP10QQuickView(
    QQuickView *view) {
  return QQuickViewPrivate::get(view);
}

//  const QQuickViewPrivate *QQuickViewPrivate::get(const QQuickView *view)
extern "C" Q_DECL_EXPORT
const QQuickViewPrivate *ritual_ZN17QQuickViewPrivate3getEPK10QQuickView(
    const QQuickView *view) {
  return QQuickViewPrivate::get(view);
}

//  QQuickViewPrivate::QQuickViewPrivate()
extern "C" Q_DECL_EXPORT
QQuickViewPrivate *ritual_ZN17QQuickViewPrivateC1Ev() {
  return new CuteQQuickViewPrivate();
}

//  QQuickViewPrivate::~QQuickViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivateD1Ev(QQuickViewPrivate *self) {
  delete self;
}

//  ExecuteState QQuickViewPrivate::executeHelper()
extern "C" Q_DECL_EXPORT
QQuickViewPrivate::ExecuteState ritual_ZN17QQuickViewPrivate13executeHelperEv(
    QQuickViewPrivate *self) {
  return self->executeHelper();
}

//  void QQuickViewPrivate::execute()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate7executeEv(QQuickViewPrivate *self) {
  self->execute();
}

//  void QQuickViewPrivate::execute(QAnyStringView uri, QAnyStringView
//      typeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate7executeE14QAnyStringViewS0_(
    QQuickViewPrivate *self,
    const QString *uri,
    const QString *typeName) {
  self->execute(QAnyStringView(*uri), QAnyStringView(*typeName));
}

//  void QQuickViewPrivate::itemGeometryChanged(QQuickItem *item,
//      QQuickGeometryChange change, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickViewPrivate *self,
    QQuickItem *item,
    const QQuickGeometryChange *change,
    const QRectF *a2) {
  self->itemGeometryChanged(item, *change, *a2);
}

//  void QQuickViewPrivate::initResize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate10initResizeEv(QQuickViewPrivate *self) {
  self->initResize();
}

//  void QQuickViewPrivate::updateSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate10updateSizeEv(QQuickViewPrivate *self) {
  self->updateSize();
}

//  bool QQuickViewPrivate::setRootObject(QObject *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickViewPrivate13setRootObjectEP7QObject(
    QQuickViewPrivate *self,
    QObject *a0) {
  return self->setRootObject(a0);
}

//  void QQuickViewPrivate::init(QQmlEngine *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickViewPrivate4initEP10QQmlEngine(
    QQuickViewPrivate *self,
    QQmlEngine *e) {
  self->init(e);
}

//  QSize QQuickViewPrivate::rootObjectSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK17QQuickViewPrivate14rootObjectSizeEv(
    const QQuickViewPrivate *self) {
  return new QSize(self->rootObjectSize());
}

//  a Python function taken by a CuteQQuickViewPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickViewPrivate(
    QQuickViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickViewPrivate *>(self)->take(key, call);
}

//  void QQuickViewPrivate::itemGeometryChanged(QQuickItem *item,
//      QQuickGeometryChange change, const QRectF &a2)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickViewPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickViewPrivate *self,
    QQuickItem *item,
    const QQuickGeometryChange *change,
    const QRectF *a2) {
  self->QQuickViewPrivate::itemGeometryChanged(item, *change, *a2);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>
#include <QtCore/qelapsedtimer.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QUrl QQuickViewPrivate::source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_17QQuickViewPrivate6source(QQuickViewPrivate *self) {
  return &self->source;
}

//  writes the data member QUrl QQuickViewPrivate::source
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate6source(
    QQuickViewPrivate *self,
    const QUrl *value) {
  self->source = *value;
}

//  reads the data member QQmlComponent * QQuickViewPrivate::component
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_17QQuickViewPrivate9component(
    QQuickViewPrivate *self) {
  return self->component;
}

//  writes the data member QQmlComponent * QQuickViewPrivate::component
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate9component(
    QQuickViewPrivate *self,
    QQmlComponent *value) {
  self->component = value;
}

//  reads the data member QQuickView::ResizeMode
//      QQuickViewPrivate::resizeMode
extern "C" Q_DECL_EXPORT
QQuickView::ResizeMode ritual_get_17QQuickViewPrivate10resizeMode(
    QQuickViewPrivate *self) {
  return self->resizeMode;
}

//  writes the data member QQuickView::ResizeMode
//      QQuickViewPrivate::resizeMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate10resizeMode(
    QQuickViewPrivate *self,
    QQuickView::ResizeMode value) {
  self->resizeMode = value;
}

//  reads the data member QSize QQuickViewPrivate::initialSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_17QQuickViewPrivate11initialSize(QQuickViewPrivate *self) {
  return &self->initialSize;
}

//  writes the data member QSize QQuickViewPrivate::initialSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate11initialSize(
    QQuickViewPrivate *self,
    const QSize *value) {
  self->initialSize = *value;
}

//  reads the data member QElapsedTimer QQuickViewPrivate::frameTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_17QQuickViewPrivate10frameTimer(
    QQuickViewPrivate *self) {
  return &self->frameTimer;
}

//  writes the data member QElapsedTimer QQuickViewPrivate::frameTimer
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate10frameTimer(
    QQuickViewPrivate *self,
    const QElapsedTimer *value) {
  self->frameTimer = *value;
}

//  reads the data member QVariantMap QQuickViewPrivate::initialProperties
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_get_17QQuickViewPrivate17initialProperties(
    QQuickViewPrivate *self) {
  return &self->initialProperties;
}

//  writes the data member QVariantMap QQuickViewPrivate::initialProperties
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate17initialProperties(
    QQuickViewPrivate *self,
    const QMap<QString, QVariant> *value) {
  self->initialProperties = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/qquickitem.h>
#include <QtQml/QtQml>
#include <QtQml/qqmlengine.h>

//  reads the data member QPointer<QQuickItem> QQuickViewPrivate::root
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_17QQuickViewPrivate4root(QQuickViewPrivate *self) {
  return (self->root).data();
}

//  writes the data member QPointer<QQuickItem> QQuickViewPrivate::root
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate4root(
    QQuickViewPrivate *self,
    QQuickItem *value) {
  self->root = QPointer<QQuickItem>(value);
}

//  reads the data member QPointer<QQmlEngine> QQuickViewPrivate::engine
extern "C" Q_DECL_EXPORT
QQmlEngine *ritual_get_17QQuickViewPrivate6engine(QQuickViewPrivate *self) {
  return (self->engine).data();
}

//  writes the data member QPointer<QQmlEngine> QQuickViewPrivate::engine
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickViewPrivate6engine(
    QQuickViewPrivate *self,
    QQmlEngine *value) {
  self->engine = QPointer<QQmlEngine>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickViewPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickViewPrivate>());
}
