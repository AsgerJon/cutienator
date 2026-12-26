//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicssceneevent.h, Qt 6.12.0. Changes made here are lost.
//  Edited by hand on 2026-12-26 (the ledger's P343): the types a QDebug asks.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicssceneevent.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QGraphicsSceneEvent that Python can take functions over in. Every QGraphicsSceneEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQGraphicsSceneEventCall0)(const void *, bool, int *);
typedef void * (*CuteQGraphicsSceneEventCall1)(const void *, int *);
class CuteQGraphicsSceneEvent : public QGraphicsSceneEvent {
public:
  using QGraphicsSceneEvent::QGraphicsSceneEvent;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneEventCall0 cuteCall = reinterpret_cast<CuteQGraphicsSceneEventCall0>(taken[0]);
      cuteCall(this, accepted, &cuteHandled);
      if (cuteHandled) return;
    }
    QEvent::setAccepted(accepted);
  }

  //  QEvent *QEvent::clone() const
  QEvent *clone() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsSceneEventCall1 cuteCall = reinterpret_cast<CuteQGraphicsSceneEventCall1>(taken[1]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QEvent *>(cuteGiven);
    }
    return QEvent::clone();
  }
};

//  QGraphicsSceneEvent::QGraphicsSceneEvent(Type type)
extern "C" Q_DECL_EXPORT
QGraphicsSceneEvent *ritual_ZN19QGraphicsSceneEventC1EN6QEvent4TypeE(
    QEvent::Type type) {
  return new CuteQGraphicsSceneEvent(type);
}

//  QGraphicsSceneEvent::~QGraphicsSceneEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneEventD1Ev(QGraphicsSceneEvent *self) {
  delete self;
}

//  QWidget *QGraphicsSceneEvent::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK19QGraphicsSceneEvent6widgetEv(
    const QGraphicsSceneEvent *self) {
  return self->widget();
}

//  void QGraphicsSceneEvent::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneEvent9setWidgetEP7QWidget(
    QGraphicsSceneEvent *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  quint64 QGraphicsSceneEvent::timestamp() const
extern "C" Q_DECL_EXPORT
quint64 ritual_ZNK19QGraphicsSceneEvent9timestampEv(
    const QGraphicsSceneEvent *self) {
  return self->timestamp();
}

//  void QGraphicsSceneEvent::setTimestamp(quint64 ts)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QGraphicsSceneEvent12setTimestampEy(
    QGraphicsSceneEvent *self,
    quint64 ts) {
  self->setTimestamp(ts);
}

//  QGraphicsSceneEvent::QGraphicsSceneEvent(QGraphicsSceneEventPrivate &dd,
//      Type type)
extern "C" Q_DECL_EXPORT
QGraphicsSceneEvent *ritual_ZN19QGraphicsSceneEventC1ER26QGraphicsSceneEventPrivateN6QEvent4TypeE(
    QGraphicsSceneEventPrivate *dd,
    QEvent::Type type) {
  return new CuteQGraphicsSceneEvent(*dd, type);
}

//  QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsSceneEventPrivate *ritual_ZN19QGraphicsSceneEvent6d_funcEv(
    QGraphicsSceneEvent *self) {
  return self->d_func();
}

//  const QGraphicsSceneEventPrivate *QGraphicsSceneEvent::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsSceneEventPrivate *ritual_ZNK19QGraphicsSceneEvent6d_funcEv(
    const QGraphicsSceneEvent *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsSceneEvent, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsSceneEvent(
    QGraphicsSceneEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsSceneEvent *>(self)->take(key, call);
}

//  the QMetaType of QGraphicsSceneEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsSceneEvent() {
  return new QMetaType(QMetaType::fromType<QGraphicsSceneEvent>());
}

//  An address of a QGraphicsSceneEvent and its QMetaType, with the operator Qt
//      writes one into a QDebug by: QMetaType knows none for an address
//      itself. By hand on 2026-12-26 (the ledger's P343).
struct CuteSaidQGraphicsSceneEvent {
  QGraphicsSceneEvent *one;
};

QDebug operator<<(QDebug debug, const CuteSaidQGraphicsSceneEvent &said) {
  return debug << said.one;
}

extern "C" Q_DECL_EXPORT
QMetaType *ritual_address_type_QGraphicsSceneEvent() {
  return new QMetaType(QMetaType::fromType<CuteSaidQGraphicsSceneEvent>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
