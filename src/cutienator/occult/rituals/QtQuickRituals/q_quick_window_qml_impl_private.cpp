//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickwindowmodule_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickwindowmodule_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpalette.h>
#include <QtCore/qrect.h>
#include <cstring>

//  A QQuickWindowQmlImplPrivate that Python can take functions over in. Every QQuickWindowQmlImplPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickWindowQmlImplPrivateCall0)(const void *, QQuickPalette *, int *);
typedef void (*CuteQQuickWindowQmlImplPrivateCall1)(const void *, const QPalette *, int *);
typedef void (*CuteQQuickWindowQmlImplPrivateCall2)(const void *, int *);
typedef void (*CuteQQuickWindowQmlImplPrivateCall3)(const void *, int, int, int *);
typedef void (*CuteQQuickWindowQmlImplPrivateCall4)(const void *, QMouseEvent *, int *);
typedef void * (*CuteQQuickWindowQmlImplPrivateCall5)(const void *, int *);
typedef const QPalette * (*CuteQQuickWindowQmlImplPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickWindowQmlImplPrivateCall7)(const void *, bool, int *);
typedef const QRectF * (*CuteQQuickWindowQmlImplPrivateCall8)(const void *, const QRectF *, int *);
typedef bool (*CuteQQuickWindowQmlImplPrivateCall9)(const void *, int *);
typedef bool (*CuteQQuickWindowQmlImplPrivateCall10)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickWindowQmlImplPrivateCall11)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickWindowQmlImplPrivate : public QQuickWindowQmlImplPrivate {
public:
  using QQuickWindowQmlImplPrivate::QQuickWindowQmlImplPrivate;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate10setPaletteEP13QQuickPalette")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN19QQuickWindowPrivate22updateChildrenPalettesERK8QPalette")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16clearFocusObjectEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11FocusReasonE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseEvent")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate13eventReceiverEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate13windowPaletteEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14QWindowPrivate10setVisibleEb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate30participatesInLastWindowClosedEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14QWindowPrivate14treatAsVisibleEv")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickWindowPrivate::setPalette(QQuickPalette *p)
  void setPalette(QQuickPalette *p) override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall0 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall0>(taken[0]);
      call(this, p, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setPalette(p);
  }

  //  void QQuickWindowPrivate::updateChildrenPalettes(const QPalette
  //      &parentPalette)
  void updateChildrenPalettes(const QPalette &parentPalette) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall1 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall1>(taken[1]);
      call(this, &parentPalette, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::updateChildrenPalettes(parentPalette);
  }

  //  void QQuickWindowPrivate::clearFocusObject()
  void clearFocusObject() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall2 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall2>(taken[2]);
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
    if (taken[3]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall3 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall3>(taken[3]);
      call(this, static_cast<int>(a0), static_cast<int>(a1), &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::setFocusToTarget(a0, a1);
  }

  //  void QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
  //      *event)
  void maybeSynthesizeContextMenuEvent(QMouseEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall4 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QQuickWindowPrivate::maybeSynthesizeContextMenuEvent(event);
  }

  //  QWindow *QWindowPrivate::eventReceiver()
  QWindow *eventReceiver() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall5 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall5>(taken[5]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QWindow *>(given);
    }
    return QWindowPrivate::eventReceiver();
  }

  //  QPalette QWindowPrivate::windowPalette() const
  QPalette windowPalette() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall6 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall6>(taken[6]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::windowPalette();
  }

  //  void QWindowPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall7 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall7>(taken[7]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QWindowPrivate::setVisible(visible);
  }

  //  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
  //      const
  QRectF closestAcceptableGeometry(const QRectF &rect) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall8 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall8>(taken[8]);
      const QRectF * given = call(this, &rect, &handled);
      if (handled && given) return *given;
    }
    return QWindowPrivate::closestAcceptableGeometry(rect);
  }

  //  bool QWindowPrivate::participatesInLastWindowClosed() const
  bool participatesInLastWindowClosed() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall9 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall9>(taken[9]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::participatesInLastWindowClosed();
  }

  //  bool QWindowPrivate::treatAsVisible() const
  bool treatAsVisible() const override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall10 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QWindowPrivate::treatAsVisible();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickWindowQmlImplPrivateCall11 call = reinterpret_cast<CuteQQuickWindowQmlImplPrivateCall11>(taken[11]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickWindowQmlImplPrivate::QQuickWindowQmlImplPrivate()
extern "C" Q_DECL_EXPORT
QQuickWindowQmlImplPrivate *ritual_ZN26QQuickWindowQmlImplPrivateC1Ev() {
  return new CuteQQuickWindowQmlImplPrivate();
}

//  a Python function taken by a CuteQQuickWindowQmlImplPrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickWindowQmlImplPrivate(
    QQuickWindowQmlImplPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickWindowQmlImplPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/private/qv4persistent_p.h>
#include <QtCore/qobjectdefs.h>

//  reads the data member bool QQuickWindowQmlImplPrivate::componentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickWindowQmlImplPrivate17componentComplete(
    QQuickWindowQmlImplPrivate *self) {
  return self->componentComplete;
}

//  writes the data member bool QQuickWindowQmlImplPrivate::componentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate17componentComplete(
    QQuickWindowQmlImplPrivate *self,
    bool value) {
  self->componentComplete = value;
}

//  reads the data member bool QQuickWindowQmlImplPrivate::visible
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickWindowQmlImplPrivate7visible(
    QQuickWindowQmlImplPrivate *self) {
  return self->visible;
}

//  writes the data member bool QQuickWindowQmlImplPrivate::visible
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate7visible(
    QQuickWindowQmlImplPrivate *self,
    bool value) {
  self->visible = value;
}

//  reads the data member bool
//      QQuickWindowQmlImplPrivate::visibleExplicitlySet
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickWindowQmlImplPrivate20visibleExplicitlySet(
    QQuickWindowQmlImplPrivate *self) {
  return self->visibleExplicitlySet;
}

//  writes the data member bool
//      QQuickWindowQmlImplPrivate::visibleExplicitlySet
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate20visibleExplicitlySet(
    QQuickWindowQmlImplPrivate *self,
    bool value) {
  self->visibleExplicitlySet = value;
}

//  reads the data member bool
//      QQuickWindowQmlImplPrivate::visibilityExplicitlySet
extern "C" Q_DECL_EXPORT
bool ritual_get_26QQuickWindowQmlImplPrivate23visibilityExplicitlySet(
    QQuickWindowQmlImplPrivate *self) {
  return self->visibilityExplicitlySet;
}

//  writes the data member bool
//      QQuickWindowQmlImplPrivate::visibilityExplicitlySet
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate23visibilityExplicitlySet(
    QQuickWindowQmlImplPrivate *self,
    bool value) {
  self->visibilityExplicitlySet = value;
}

//  reads the data member QV4::PersistentValue
//      QQuickWindowQmlImplPrivate::rootItemMarker
extern "C" Q_DECL_EXPORT
QV4::PersistentValue *ritual_get_26QQuickWindowQmlImplPrivate14rootItemMarker(
    QQuickWindowQmlImplPrivate *self) {
  return &self->rootItemMarker;
}

//  writes the data member QV4::PersistentValue
//      QQuickWindowQmlImplPrivate::rootItemMarker
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate14rootItemMarker(
    QQuickWindowQmlImplPrivate *self,
    const QV4::PersistentValue *value) {
  self->rootItemMarker = *value;
}

//  reads the data member QMetaObject::Connection
//      QQuickWindowQmlImplPrivate::itemParentWindowChangeListener
extern "C" Q_DECL_EXPORT
QMetaObject::Connection *ritual_get_26QQuickWindowQmlImplPrivate30itemParentWindowChangeListener(
    QQuickWindowQmlImplPrivate *self) {
  return &self->itemParentWindowChangeListener;
}

//  writes the data member QMetaObject::Connection
//      QQuickWindowQmlImplPrivate::itemParentWindowChangeListener
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate30itemParentWindowChangeListener(
    QQuickWindowQmlImplPrivate *self,
    const QMetaObject::Connection *value) {
  self->itemParentWindowChangeListener = *value;
}

//  reads the data member QObject * QQuickWindowQmlImplPrivate::visualParent
extern "C" Q_DECL_EXPORT
QObject *ritual_get_26QQuickWindowQmlImplPrivate12visualParent(
    QQuickWindowQmlImplPrivate *self) {
  return self->visualParent;
}

//  writes the data member QObject * QQuickWindowQmlImplPrivate::visualParent
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate12visualParent(
    QQuickWindowQmlImplPrivate *self,
    QObject *value) {
  self->visualParent = value;
}

//  reads the data member qreal QQuickWindowQmlImplPrivate::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_26QQuickWindowQmlImplPrivate1z(
    QQuickWindowQmlImplPrivate *self) {
  return self->z;
}

//  writes the data member qreal QQuickWindowQmlImplPrivate::z
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate1z(
    QQuickWindowQmlImplPrivate *self,
    qreal value) {
  self->z = value;
}

//  reads the data member QQuickScreenInfo *
//      QQuickWindowQmlImplPrivate::screenInfo
extern "C" Q_DECL_EXPORT
QQuickScreenInfo *ritual_get_26QQuickWindowQmlImplPrivate10screenInfo(
    QQuickWindowQmlImplPrivate *self) {
  return self->screenInfo;
}

//  writes the data member QQuickScreenInfo *
//      QQuickWindowQmlImplPrivate::screenInfo
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate10screenInfo(
    QQuickWindowQmlImplPrivate *self,
    QQuickScreenInfo *value) {
  self->screenInfo = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QQuickWindow::Visibility
//      QQuickWindowQmlImplPrivate::visibility
extern "C" Q_DECL_EXPORT
QQuickWindow::Visibility ritual_get_26QQuickWindowQmlImplPrivate10visibility(
    QQuickWindowQmlImplPrivate *self) {
  return self->visibility;
}

//  writes the data member QQuickWindow::Visibility
//      QQuickWindowQmlImplPrivate::visibility
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate10visibility(
    QQuickWindowQmlImplPrivate *self,
    QQuickWindow::Visibility value) {
  self->visibility = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/private/qquickwindowcontainer_p.h>

//  reads the data member QPointer<QQuickWindowContainer>
//      QQuickWindowQmlImplPrivate::windowContainer
extern "C" Q_DECL_EXPORT
QQuickWindowContainer *ritual_get_26QQuickWindowQmlImplPrivate15windowContainer(
    QQuickWindowQmlImplPrivate *self) {
  return (self->windowContainer).data();
}

//  writes the data member QPointer<QQuickWindowContainer>
//      QQuickWindowQmlImplPrivate::windowContainer
extern "C" Q_DECL_EXPORT
void ritual_set_26QQuickWindowQmlImplPrivate15windowContainer(
    QQuickWindowQmlImplPrivate *self,
    QQuickWindowContainer *value) {
  self->windowContainer = QPointer<QQuickWindowContainer>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickWindowQmlImplPrivate, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWindowQmlImplPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickWindowQmlImplPrivate>());
}
