//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/abstractdomain_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/abstractdomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A AbstractDomain that Python can take functions over in. Every AbstractDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteAbstractDomainCall0)(const void *, const QSizeF *, int *);
typedef int (*CuteAbstractDomainCall1)(const void *, int *);
typedef void (*CuteAbstractDomainCall2)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CuteAbstractDomainCall3)(const void *, const QRectF *, int *);
typedef void (*CuteAbstractDomainCall4)(const void *, const QRectF *, int *);
typedef void (*CuteAbstractDomainCall5)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CuteAbstractDomainCall6)(const void *, const QPointF *, bool *, int *);
typedef const QPointF * (*CuteAbstractDomainCall7)(const void *, const QPointF *, int *);
typedef const QList<QPointF> * (*CuteAbstractDomainCall8)(const void *, const QList<QPointF> *, int *);
typedef bool (*CuteAbstractDomainCall9)(const void *, QAbstractAxis *, int *);
typedef bool (*CuteAbstractDomainCall10)(const void *, QAbstractAxis *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstractDomainCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstractDomainCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractDomainCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractDomainCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractDomainCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractDomainCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstractDomainCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteAbstractDomain : public AbstractDomain {
public:
  using AbstractDomain::AbstractDomain;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14AbstractDomain7setSizeERK6QSizeF")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4typeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain8setRangeEdddd")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain6zoomInERK6QRectF")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7zoomOutERK6QRectF")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4moveEdd")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain20calculateDomainPointERK7QPointF")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10attachAxisEP13QAbstractAxis")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10detachAxisEP13QAbstractAxis")) {
      taken[10] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[16] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[17] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void AbstractDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall0 cuteCall = reinterpret_cast<CuteAbstractDomainCall0>(taken[0]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractDomain::setSize(size);
  }

  //  DomainType AbstractDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall1 cuteCall = reinterpret_cast<CuteAbstractDomainCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return AbstractDomain::DomainType();
  }

  //  void AbstractDomain::setRange(qreal minX, qreal maxX, qreal minY,
  //      qreal maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall2 cuteCall = reinterpret_cast<CuteAbstractDomainCall2>(taken[2]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall3 cuteCall = reinterpret_cast<CuteAbstractDomainCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall4 cuteCall = reinterpret_cast<CuteAbstractDomainCall4>(taken[4]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void AbstractDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall5 cuteCall = reinterpret_cast<CuteAbstractDomainCall5>(taken[5]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QPointF AbstractDomain::calculateGeometryPoint(const QPointF &point,
  //      bool &ok) const
  QPointF calculateGeometryPoint(
      const QPointF &point,
      bool &ok) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall6 cuteCall = reinterpret_cast<CuteAbstractDomainCall6>(taken[6]);
      const QPointF * cuteGiven = cuteCall(this, &point, &ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPointF();
  }

  //  QPointF AbstractDomain::calculateDomainPoint(const QPointF &point)
  //      const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall7 cuteCall = reinterpret_cast<CuteAbstractDomainCall7>(taken[7]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QPointF();
  }

  //  QList<QPointF> AbstractDomain::calculateGeometryPoints(const
  //      QList<QPointF> &list) const
  QList<QPointF> calculateGeometryPoints(
      const QList<QPointF> &list) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall8 cuteCall = reinterpret_cast<CuteAbstractDomainCall8>(taken[8]);
      const QList<QPointF> * cuteGiven = cuteCall(this, &list, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QList<QPointF>();
  }

  //  bool AbstractDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall9 cuteCall = reinterpret_cast<CuteAbstractDomainCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return AbstractDomain::attachAxis(axis);
  }

  //  bool AbstractDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall10 cuteCall = reinterpret_cast<CuteAbstractDomainCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return AbstractDomain::detachAxis(axis);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall11 cuteCall = reinterpret_cast<CuteAbstractDomainCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall12 cuteCall = reinterpret_cast<CuteAbstractDomainCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall13 cuteCall = reinterpret_cast<CuteAbstractDomainCall13>(taken[13]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall14 cuteCall = reinterpret_cast<CuteAbstractDomainCall14>(taken[14]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall15 cuteCall = reinterpret_cast<CuteAbstractDomainCall15>(taken[15]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall16 cuteCall = reinterpret_cast<CuteAbstractDomainCall16>(taken[16]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteAbstractDomainCall17 cuteCall = reinterpret_cast<CuteAbstractDomainCall17>(taken[17]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : AbstractDomain::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return AbstractDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *AbstractDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14AbstractDomain10metaObjectEv(
    const AbstractDomain *self) {
  return self->metaObject();
}

//  void *AbstractDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14AbstractDomain11qt_metacastEPKc(
    AbstractDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int AbstractDomain::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14AbstractDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    AbstractDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString AbstractDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14AbstractDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(AbstractDomain::tr(s, c, n));
}

//  AbstractDomain::~AbstractDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomainD1Ev(AbstractDomain *self) {
  delete self;
}

//  void AbstractDomain::setSize(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7setSizeERK6QSizeF(
    AbstractDomain *self,
    const QSizeF *size) {
  self->setSize(*size);
}

//  QSizeF AbstractDomain::size() const
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZNK14AbstractDomain4sizeEv(const AbstractDomain *self) {
  return new QSizeF(self->size());
}

//  DomainType AbstractDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN14AbstractDomain4typeEv(
    AbstractDomain *self) {
  return self->type();
}

//  void AbstractDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain8setRangeEdddd(
    AbstractDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->setRange(minX, maxX, minY, maxY);
}

//  void AbstractDomain::setRangeX(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain9setRangeXEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->setRangeX(min, max);
}

//  void AbstractDomain::setRangeY(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain9setRangeYEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->setRangeY(min, max);
}

//  void AbstractDomain::setMinX(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7setMinXEd(AbstractDomain *self, qreal min) {
  self->setMinX(min);
}

//  void AbstractDomain::setMaxX(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7setMaxXEd(AbstractDomain *self, qreal max) {
  self->setMaxX(max);
}

//  void AbstractDomain::setMinY(qreal min)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7setMinYEd(AbstractDomain *self, qreal min) {
  self->setMinY(min);
}

//  void AbstractDomain::setMaxY(qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7setMaxYEd(AbstractDomain *self, qreal max) {
  self->setMaxY(max);
}

//  qreal AbstractDomain::minX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain4minXEv(const AbstractDomain *self) {
  return self->minX();
}

//  qreal AbstractDomain::maxX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain4maxXEv(const AbstractDomain *self) {
  return self->maxX();
}

//  qreal AbstractDomain::minY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain4minYEv(const AbstractDomain *self) {
  return self->minY();
}

//  qreal AbstractDomain::maxY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain4maxYEv(const AbstractDomain *self) {
  return self->maxY();
}

//  qreal AbstractDomain::spanX() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain5spanXEv(const AbstractDomain *self) {
  return self->spanX();
}

//  qreal AbstractDomain::spanY() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14AbstractDomain5spanYEv(const AbstractDomain *self) {
  return self->spanY();
}

//  bool AbstractDomain::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14AbstractDomain7isEmptyEv(const AbstractDomain *self) {
  return self->isEmpty();
}

//  void AbstractDomain::blockRangeSignals(bool block)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain17blockRangeSignalsEb(
    AbstractDomain *self,
    bool block) {
  self->blockRangeSignals(block);
}

//  bool AbstractDomain::rangeSignalsBlocked() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14AbstractDomain19rangeSignalsBlockedEv(
    const AbstractDomain *self) {
  return self->rangeSignalsBlocked();
}

//  void AbstractDomain::zoomReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain9zoomResetEv(AbstractDomain *self) {
  self->zoomReset();
}

//  void AbstractDomain::storeZoomReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain14storeZoomResetEv(AbstractDomain *self) {
  self->storeZoomReset();
}

//  bool AbstractDomain::isZoomed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN14AbstractDomain8isZoomedEv(AbstractDomain *self) {
  return self->isZoomed();
}

//  void AbstractDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain6zoomInERK6QRectF(
    AbstractDomain *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void AbstractDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7zoomOutERK6QRectF(
    AbstractDomain *self,
    const QRectF *rect) {
  self->zoomOut(*rect);
}

//  void AbstractDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain4moveEdd(
    AbstractDomain *self,
    qreal dx,
    qreal dy) {
  self->move(dx, dy);
}

//  QPointF AbstractDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb(
    const AbstractDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->calculateGeometryPoint(*point, *ok));
}

//  QPointF AbstractDomain::calculateDomainPoint(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK14AbstractDomain20calculateDomainPointERK7QPointF(
    const AbstractDomain *self,
    const QPointF *point) {
  return new QPointF(self->calculateDomainPoint(*point));
}

//  QList<QPointF> AbstractDomain::calculateGeometryPoints(const
//      QList<QPointF> &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const AbstractDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(self->calculateGeometryPoints(*list));
}

//  bool AbstractDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14AbstractDomain10attachAxisEP13QAbstractAxis(
    AbstractDomain *self,
    QAbstractAxis *axis) {
  return self->attachAxis(axis);
}

//  bool AbstractDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14AbstractDomain10detachAxisEP13QAbstractAxis(
    AbstractDomain *self,
    QAbstractAxis *axis) {
  return self->detachAxis(axis);
}

//  void AbstractDomain::looseNiceNumbers(qreal &min, qreal &max, int
//      &ticksCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain16looseNiceNumbersERdS0_Ri(
    qreal *min,
    qreal *max,
    int *ticksCount) {
  AbstractDomain::looseNiceNumbers(*min, *max, *ticksCount);
}

//  qreal AbstractDomain::niceNumber(qreal x, bool ceiling)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN14AbstractDomain10niceNumberEdb(qreal x, bool ceiling) {
  return AbstractDomain::niceNumber(x, ceiling);
}

//  void AbstractDomain::setReverseX(bool reverse)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain11setReverseXEb(
    AbstractDomain *self,
    bool reverse) {
  self->setReverseX(reverse);
}

//  void AbstractDomain::setReverseY(bool reverse)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain11setReverseYEb(
    AbstractDomain *self,
    bool reverse) {
  self->setReverseY(reverse);
}

//  bool AbstractDomain::isReverseX() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14AbstractDomain10isReverseXEv(const AbstractDomain *self) {
  return self->isReverseX();
}

//  bool AbstractDomain::isReverseY() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14AbstractDomain10isReverseYEv(const AbstractDomain *self) {
  return self->isReverseY();
}

//  void AbstractDomain::updated()
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain7updatedEv(AbstractDomain *self) {
  self->updated();
}

//  void AbstractDomain::rangeHorizontalChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain22rangeHorizontalChangedEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->rangeHorizontalChanged(min, max);
}

//  void AbstractDomain::rangeVerticalChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain20rangeVerticalChangedEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->rangeVerticalChanged(min, max);
}

//  void AbstractDomain::handleVerticalAxisRangeChanged(qreal min, qreal max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain30handleVerticalAxisRangeChangedEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->handleVerticalAxisRangeChanged(min, max);
}

//  void AbstractDomain::handleHorizontalAxisRangeChanged(qreal min, qreal
//      max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain32handleHorizontalAxisRangeChangedEdd(
    AbstractDomain *self,
    qreal min,
    qreal max) {
  self->handleHorizontalAxisRangeChanged(min, max);
}

//  void AbstractDomain::handleReverseXChanged(bool reverse)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain21handleReverseXChangedEb(
    AbstractDomain *self,
    bool reverse) {
  self->handleReverseXChanged(reverse);
}

//  void AbstractDomain::handleReverseYChanged(bool reverse)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain21handleReverseYChangedEb(
    AbstractDomain *self,
    bool reverse) {
  self->handleReverseYChanged(reverse);
}

//  void AbstractDomain::adjustLogDomainRanges(qreal &min, qreal &max)
extern "C" Q_DECL_EXPORT
void ritual_ZN14AbstractDomain21adjustLogDomainRangesERdS0_(
    AbstractDomain *self,
    qreal *min,
    qreal *max) {
  self->adjustLogDomainRanges(*min, *max);
}

//  QRectF AbstractDomain::fixZoomRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN14AbstractDomain11fixZoomRectERK6QRectF(
    AbstractDomain *self,
    const QRectF *rect) {
  return new QRectF(self->fixZoomRect(*rect));
}

//  a Python function taken by a CuteAbstractDomain, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_AbstractDomain(
    AbstractDomain *self,
    const char *key,
    void *call) {
  return static_cast<CuteAbstractDomain *>(self)->take(key, call);
}

//  the method list moc wrote for AbstractDomain, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_AbstractDomain() {
  return &AbstractDomain::staticMetaObject;
}

//  void AbstractDomain::setSize(const QSizeF &size)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14AbstractDomain7setSizeERK6QSizeF(
    AbstractDomain *self,
    const QSizeF *size) {
  self->AbstractDomain::setSize(*size);
}

//  bool AbstractDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14AbstractDomain10attachAxisEP13QAbstractAxis(
    AbstractDomain *self,
    QAbstractAxis *axis) {
  return self->AbstractDomain::attachAxis(axis);
}

//  bool AbstractDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN14AbstractDomain10detachAxisEP13QAbstractAxis(
    AbstractDomain *self,
    QAbstractAxis *axis) {
  return self->AbstractDomain::detachAxis(axis);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal AbstractDomain::m_minX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain6m_minX(AbstractDomain *self) {
  return self->m_minX;
}

//  writes the data member qreal AbstractDomain::m_minX
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain6m_minX(AbstractDomain *self, qreal value) {
  self->m_minX = value;
}

//  reads the data member qreal AbstractDomain::m_maxX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain6m_maxX(AbstractDomain *self) {
  return self->m_maxX;
}

//  writes the data member qreal AbstractDomain::m_maxX
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain6m_maxX(AbstractDomain *self, qreal value) {
  self->m_maxX = value;
}

//  reads the data member qreal AbstractDomain::m_minY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain6m_minY(AbstractDomain *self) {
  return self->m_minY;
}

//  writes the data member qreal AbstractDomain::m_minY
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain6m_minY(AbstractDomain *self, qreal value) {
  self->m_minY = value;
}

//  reads the data member qreal AbstractDomain::m_maxY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain6m_maxY(AbstractDomain *self) {
  return self->m_maxY;
}

//  writes the data member qreal AbstractDomain::m_maxY
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain6m_maxY(AbstractDomain *self, qreal value) {
  self->m_maxY = value;
}

//  reads the data member QSizeF AbstractDomain::m_size
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_14AbstractDomain6m_size(AbstractDomain *self) {
  return &self->m_size;
}

//  writes the data member QSizeF AbstractDomain::m_size
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain6m_size(
    AbstractDomain *self,
    const QSizeF *value) {
  self->m_size = *value;
}

//  reads the data member bool AbstractDomain::m_signalsBlocked
extern "C" Q_DECL_EXPORT
bool ritual_get_14AbstractDomain16m_signalsBlocked(AbstractDomain *self) {
  return self->m_signalsBlocked;
}

//  writes the data member bool AbstractDomain::m_signalsBlocked
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain16m_signalsBlocked(
    AbstractDomain *self,
    bool value) {
  self->m_signalsBlocked = value;
}

//  reads the data member bool AbstractDomain::m_zoomed
extern "C" Q_DECL_EXPORT
bool ritual_get_14AbstractDomain8m_zoomed(AbstractDomain *self) {
  return self->m_zoomed;
}

//  writes the data member bool AbstractDomain::m_zoomed
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain8m_zoomed(AbstractDomain *self, bool value) {
  self->m_zoomed = value;
}

//  reads the data member qreal AbstractDomain::m_zoomResetMinX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain15m_zoomResetMinX(AbstractDomain *self) {
  return self->m_zoomResetMinX;
}

//  writes the data member qreal AbstractDomain::m_zoomResetMinX
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain15m_zoomResetMinX(
    AbstractDomain *self,
    qreal value) {
  self->m_zoomResetMinX = value;
}

//  reads the data member qreal AbstractDomain::m_zoomResetMaxX
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain15m_zoomResetMaxX(AbstractDomain *self) {
  return self->m_zoomResetMaxX;
}

//  writes the data member qreal AbstractDomain::m_zoomResetMaxX
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain15m_zoomResetMaxX(
    AbstractDomain *self,
    qreal value) {
  self->m_zoomResetMaxX = value;
}

//  reads the data member qreal AbstractDomain::m_zoomResetMinY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain15m_zoomResetMinY(AbstractDomain *self) {
  return self->m_zoomResetMinY;
}

//  writes the data member qreal AbstractDomain::m_zoomResetMinY
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain15m_zoomResetMinY(
    AbstractDomain *self,
    qreal value) {
  self->m_zoomResetMinY = value;
}

//  reads the data member qreal AbstractDomain::m_zoomResetMaxY
extern "C" Q_DECL_EXPORT
qreal ritual_get_14AbstractDomain15m_zoomResetMaxY(AbstractDomain *self) {
  return self->m_zoomResetMaxY;
}

//  writes the data member qreal AbstractDomain::m_zoomResetMaxY
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain15m_zoomResetMaxY(
    AbstractDomain *self,
    qreal value) {
  self->m_zoomResetMaxY = value;
}

//  reads the data member bool AbstractDomain::m_reverseX
extern "C" Q_DECL_EXPORT
bool ritual_get_14AbstractDomain10m_reverseX(AbstractDomain *self) {
  return self->m_reverseX;
}

//  writes the data member bool AbstractDomain::m_reverseX
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain10m_reverseX(
    AbstractDomain *self,
    bool value) {
  self->m_reverseX = value;
}

//  reads the data member bool AbstractDomain::m_reverseY
extern "C" Q_DECL_EXPORT
bool ritual_get_14AbstractDomain10m_reverseY(AbstractDomain *self) {
  return self->m_reverseY;
}

//  writes the data member bool AbstractDomain::m_reverseY
extern "C" Q_DECL_EXPORT
void ritual_set_14AbstractDomain10m_reverseY(
    AbstractDomain *self,
    bool value) {
  self->m_reverseY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  AbstractDomain::AbstractDomain(QObject *object)
extern "C" Q_DECL_EXPORT
AbstractDomain *ritual_ZN14AbstractDomainC1EP7QObject(QObject *object) {
  return new CuteAbstractDomain(object);
}
