//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/6.12.0/QtCharts/private/xlogydomain_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCharts/6.12.0/QtCharts/private/qchartglobal_p.h>
#include <QtCharts/QtCharts>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCharts/6.12.0/QtCharts/private/xlogydomain_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A XLogYDomain that Python can take functions over in. Every XLogYDomain
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteXLogYDomainCall0)(const void *, int *);
typedef void (*CuteXLogYDomainCall1)(const void *, qreal, qreal, qreal, qreal, int *);
typedef void (*CuteXLogYDomainCall2)(const void *, const QRectF *, int *);
typedef void (*CuteXLogYDomainCall3)(const void *, const QRectF *, int *);
typedef void (*CuteXLogYDomainCall4)(const void *, qreal, qreal, int *);
typedef const QPointF * (*CuteXLogYDomainCall5)(const void *, const QPointF *, bool *, int *);
typedef const QPointF * (*CuteXLogYDomainCall6)(const void *, const QPointF *, int *);
typedef const QList<QPointF> * (*CuteXLogYDomainCall7)(const void *, const QList<QPointF> *, int *);
typedef bool (*CuteXLogYDomainCall8)(const void *, QAbstractAxis *, int *);
typedef bool (*CuteXLogYDomainCall9)(const void *, QAbstractAxis *, int *);
typedef void (*CuteXLogYDomainCall10)(const void *, const QSizeF *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteXLogYDomainCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteXLogYDomainCall12)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYDomainCall13)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYDomainCall14)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYDomainCall15)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYDomainCall16)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteXLogYDomainCall17)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteXLogYDomain : public XLogYDomain {
public:
  using XLogYDomain::XLogYDomain;
  void *taken[18] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14AbstractDomain4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain8setRangeEdddd")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain6zoomInERK6QRectF")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7zoomOutERK6QRectF")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain4moveEdd")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain22calculateGeometryPointERK7QPointFRb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain20calculateDomainPointERK7QPointF")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK14AbstractDomain23calculateGeometryPointsERK5QListI7QPointFE")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10attachAxisEP13QAbstractAxis")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain10detachAxisEP13QAbstractAxis")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN14AbstractDomain7setSizeERK6QSizeF")) {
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

  //  DomainType XLogYDomain::type()
  AbstractDomain::DomainType type() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall0 cuteCall = reinterpret_cast<CuteXLogYDomainCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<AbstractDomain::DomainType>(cuteGiven);
    }
    return XLogYDomain::type();
  }

  //  void XLogYDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
  //      maxY)
  void setRange(qreal minX, qreal maxX, qreal minY, qreal maxY) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall1 cuteCall = reinterpret_cast<CuteXLogYDomainCall1>(taken[1]);
      cuteCall(this, minX, maxX, minY, maxY, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYDomain::setRange(minX, maxX, minY, maxY);
  }

  //  void XLogYDomain::zoomIn(const QRectF &rect)
  void zoomIn(const QRectF &rect) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall2 cuteCall = reinterpret_cast<CuteXLogYDomainCall2>(taken[2]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYDomain::zoomIn(rect);
  }

  //  void XLogYDomain::zoomOut(const QRectF &rect)
  void zoomOut(const QRectF &rect) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall3 cuteCall = reinterpret_cast<CuteXLogYDomainCall3>(taken[3]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYDomain::zoomOut(rect);
  }

  //  void XLogYDomain::move(qreal dx, qreal dy)
  void move(qreal dx, qreal dy) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall4 cuteCall = reinterpret_cast<CuteXLogYDomainCall4>(taken[4]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    XLogYDomain::move(dx, dy);
  }

  //  QPointF XLogYDomain::calculateGeometryPoint(const QPointF &point,
  //      bool &ok) const
  QPointF calculateGeometryPoint(
      const QPointF &point,
      bool &ok) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall5 cuteCall = reinterpret_cast<CuteXLogYDomainCall5>(taken[5]);
      const QPointF * cuteGiven = cuteCall(this, &point, &ok, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return XLogYDomain::calculateGeometryPoint(point, ok);
  }

  //  QPointF XLogYDomain::calculateDomainPoint(const QPointF &point) const
  QPointF calculateDomainPoint(const QPointF &point) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall6 cuteCall = reinterpret_cast<CuteXLogYDomainCall6>(taken[6]);
      const QPointF * cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return XLogYDomain::calculateDomainPoint(point);
  }

  //  QList<QPointF> XLogYDomain::calculateGeometryPoints(const
  //      QList<QPointF> &list) const
  QList<QPointF> calculateGeometryPoints(
      const QList<QPointF> &list) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall7 cuteCall = reinterpret_cast<CuteXLogYDomainCall7>(taken[7]);
      const QList<QPointF> * cuteGiven = cuteCall(this, &list, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return XLogYDomain::calculateGeometryPoints(list);
  }

  //  bool XLogYDomain::attachAxis(QAbstractAxis *axis)
  bool attachAxis(QAbstractAxis *axis) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall8 cuteCall = reinterpret_cast<CuteXLogYDomainCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYDomain::attachAxis(axis);
  }

  //  bool XLogYDomain::detachAxis(QAbstractAxis *axis)
  bool detachAxis(QAbstractAxis *axis) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall9 cuteCall = reinterpret_cast<CuteXLogYDomainCall9>(taken[9]);
      bool cuteGiven = cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return XLogYDomain::detachAxis(axis);
  }

  //  void AbstractDomain::setSize(const QSizeF &size)
  void setSize(const QSizeF &size) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall10 cuteCall = reinterpret_cast<CuteXLogYDomainCall10>(taken[10]);
      cuteCall(this, &size, &cuteHandled);
      if (cuteHandled) return;
    }
    AbstractDomain::setSize(size);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteXLogYDomainCall11 cuteCall = reinterpret_cast<CuteXLogYDomainCall11>(taken[11]);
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
      CuteXLogYDomainCall12 cuteCall = reinterpret_cast<CuteXLogYDomainCall12>(taken[12]);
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
      CuteXLogYDomainCall13 cuteCall = reinterpret_cast<CuteXLogYDomainCall13>(taken[13]);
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
      CuteXLogYDomainCall14 cuteCall = reinterpret_cast<CuteXLogYDomainCall14>(taken[14]);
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
      CuteXLogYDomainCall15 cuteCall = reinterpret_cast<CuteXLogYDomainCall15>(taken[15]);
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
      CuteXLogYDomainCall16 cuteCall = reinterpret_cast<CuteXLogYDomainCall16>(taken[16]);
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
      CuteXLogYDomainCall17 cuteCall = reinterpret_cast<CuteXLogYDomainCall17>(taken[17]);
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
    return cuteClassMeta ? cuteClassMeta : XLogYDomain::metaObject();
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
    return XLogYDomain::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *XLogYDomain::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11XLogYDomain10metaObjectEv(
    const XLogYDomain *self) {
  return self->metaObject();
}

//  void *XLogYDomain::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11XLogYDomain11qt_metacastEPKc(
    XLogYDomain *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int XLogYDomain::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11XLogYDomain11qt_metacallEN11QMetaObject4CallEiPPv(
    XLogYDomain *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString XLogYDomain::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11XLogYDomain2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(XLogYDomain::tr(s, c, n));
}

//  XLogYDomain::XLogYDomain(QObject *object)
extern "C" Q_DECL_EXPORT
XLogYDomain *ritual_ZN11XLogYDomainC1EP7QObject(QObject *object) {
  return new CuteXLogYDomain(object);
}

//  XLogYDomain::~XLogYDomain()
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomainD1Ev(XLogYDomain *self) {
  delete self;
}

//  DomainType XLogYDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_ZN11XLogYDomain4typeEv(XLogYDomain *self) {
  return self->type();
}

//  void XLogYDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomain8setRangeEdddd(
    XLogYDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->setRange(minX, maxX, minY, maxY);
}

//  void XLogYDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomain6zoomInERK6QRectF(
    XLogYDomain *self,
    const QRectF *rect) {
  self->zoomIn(*rect);
}

//  void XLogYDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomain7zoomOutERK6QRectF(
    XLogYDomain *self,
    const QRectF *rect) {
  self->zoomOut(*rect);
}

//  void XLogYDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomain4moveEdd(XLogYDomain *self, qreal dx, qreal dy) {
  self->move(dx, dy);
}

//  QPointF XLogYDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11XLogYDomain22calculateGeometryPointERK7QPointFRb(
    const XLogYDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->calculateGeometryPoint(*point, *ok));
}

//  QPointF XLogYDomain::calculateDomainPoint(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK11XLogYDomain20calculateDomainPointERK7QPointF(
    const XLogYDomain *self,
    const QPointF *point) {
  return new QPointF(self->calculateDomainPoint(*point));
}

//  QList<QPointF> XLogYDomain::calculateGeometryPoints(const QList<QPointF>
//      &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK11XLogYDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const XLogYDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(self->calculateGeometryPoints(*list));
}

//  bool XLogYDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11XLogYDomain10attachAxisEP13QAbstractAxis(
    XLogYDomain *self,
    QAbstractAxis *axis) {
  return self->attachAxis(axis);
}

//  bool XLogYDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11XLogYDomain10detachAxisEP13QAbstractAxis(
    XLogYDomain *self,
    QAbstractAxis *axis) {
  return self->detachAxis(axis);
}

//  void XLogYDomain::handleVerticalAxisBaseChanged(qreal baseY)
extern "C" Q_DECL_EXPORT
void ritual_ZN11XLogYDomain29handleVerticalAxisBaseChangedEd(
    XLogYDomain *self,
    qreal baseY) {
  self->handleVerticalAxisBaseChanged(baseY);
}

//  a Python function taken by a CuteXLogYDomain, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_XLogYDomain(
    XLogYDomain *self,
    const char *key,
    void *call) {
  return static_cast<CuteXLogYDomain *>(self)->take(key, call);
}

//  the method list moc wrote for XLogYDomain, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_XLogYDomain() {
  return &XLogYDomain::staticMetaObject;
}

//  DomainType XLogYDomain::type()
extern "C" Q_DECL_EXPORT
AbstractDomain::DomainType ritual_own_ZN11XLogYDomain4typeEv(
    XLogYDomain *self) {
  return self->XLogYDomain::type();
}

//  void XLogYDomain::setRange(qreal minX, qreal maxX, qreal minY, qreal
//      maxY)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11XLogYDomain8setRangeEdddd(
    XLogYDomain *self,
    qreal minX,
    qreal maxX,
    qreal minY,
    qreal maxY) {
  self->XLogYDomain::setRange(minX, maxX, minY, maxY);
}

//  void XLogYDomain::zoomIn(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11XLogYDomain6zoomInERK6QRectF(
    XLogYDomain *self,
    const QRectF *rect) {
  self->XLogYDomain::zoomIn(*rect);
}

//  void XLogYDomain::zoomOut(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11XLogYDomain7zoomOutERK6QRectF(
    XLogYDomain *self,
    const QRectF *rect) {
  self->XLogYDomain::zoomOut(*rect);
}

//  void XLogYDomain::move(qreal dx, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11XLogYDomain4moveEdd(
    XLogYDomain *self,
    qreal dx,
    qreal dy) {
  self->XLogYDomain::move(dx, dy);
}

//  QPointF XLogYDomain::calculateDomainPoint(const QPointF &point) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK11XLogYDomain20calculateDomainPointERK7QPointF(
    const XLogYDomain *self,
    const QPointF *point) {
  return new QPointF(self->XLogYDomain::calculateDomainPoint(*point));
}

//  bool XLogYDomain::attachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11XLogYDomain10attachAxisEP13QAbstractAxis(
    XLogYDomain *self,
    QAbstractAxis *axis) {
  return self->XLogYDomain::attachAxis(axis);
}

//  bool XLogYDomain::detachAxis(QAbstractAxis *axis)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11XLogYDomain10detachAxisEP13QAbstractAxis(
    XLogYDomain *self,
    QAbstractAxis *axis) {
  return self->XLogYDomain::detachAxis(axis);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal XLogYDomain::m_logLeftY
extern "C" Q_DECL_EXPORT
qreal ritual_get_11XLogYDomain10m_logLeftY(XLogYDomain *self) {
  return self->m_logLeftY;
}

//  writes the data member qreal XLogYDomain::m_logLeftY
extern "C" Q_DECL_EXPORT
void ritual_set_11XLogYDomain10m_logLeftY(XLogYDomain *self, qreal value) {
  self->m_logLeftY = value;
}

//  reads the data member qreal XLogYDomain::m_logRightY
extern "C" Q_DECL_EXPORT
qreal ritual_get_11XLogYDomain11m_logRightY(XLogYDomain *self) {
  return self->m_logRightY;
}

//  writes the data member qreal XLogYDomain::m_logRightY
extern "C" Q_DECL_EXPORT
void ritual_set_11XLogYDomain11m_logRightY(XLogYDomain *self, qreal value) {
  self->m_logRightY = value;
}

//  reads the data member qreal XLogYDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
qreal ritual_get_11XLogYDomain10m_logBaseY(XLogYDomain *self) {
  return self->m_logBaseY;
}

//  writes the data member qreal XLogYDomain::m_logBaseY
extern "C" Q_DECL_EXPORT
void ritual_set_11XLogYDomain10m_logBaseY(XLogYDomain *self, qreal value) {
  self->m_logBaseY = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QPointF XLogYDomain::calculateGeometryPoint(const QPointF &point, bool
//      &ok) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_own_ZNK11XLogYDomain22calculateGeometryPointERK7QPointFRb(
    const XLogYDomain *self,
    const QPointF *point,
    bool *ok) {
  return new QPointF(self->XLogYDomain::calculateGeometryPoint(*point, *ok));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QPointF> XLogYDomain::calculateGeometryPoints(const QList<QPointF>
//      &list) const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_own_ZNK11XLogYDomain23calculateGeometryPointsERK5QListI7QPointFE(
    const XLogYDomain *self,
    const QList<QPointF> *list) {
  return new QList<QPointF>(
      self->XLogYDomain::calculateGeometryPoints(
          *list));
}
