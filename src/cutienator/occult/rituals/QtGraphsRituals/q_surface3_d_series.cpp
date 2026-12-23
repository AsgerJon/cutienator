//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qsurface3dseries.h, Qt 6.12.0. Changes made here are lost, save
//  the look at some properties ('cuteChecked'), written by hand on
//  2026-12-23, and what the constructors and 'setDataProxy' do beside Qt's
//  own, written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qsurface3dseries.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qimage.h>
#include <QtGui/qcolor.h>
#include <QtGraphs/qsurfacedataitem.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#include <QtCore/qcoreevent.h>
#include <QtCore/qpointer.h>
#include <QtGraphs/qsurfacedataproxy.h>

//  By hand on 2026-12-23 (the ledger's P251): runs 'work' in the place of a
//  removal a program asked for by 'deleteLater', where Qt removes the object
//  itself as it is given another, and would remove one again that is gone.
//  'work' has it removed.
namespace {
struct CuteInPlaceOfRemoval final : QObject {
  std::function<bool()> work;

  CuteInPlaceOfRemoval(QObject *watched, std::function<bool()> given)
      : work(std::move(given)) {
    //  Qt takes a filter of the same thread alone.
    if (watched->thread() == thread())
      watched->installEventFilter(this);
    QObject::connect(watched, &QObject::destroyed, this,
                     &QObject::deleteLater, Qt::DirectConnection);
  }

  bool eventFilter(QObject *, QEvent *event) override {
    return event->type() == QEvent::DeferredDelete && work();
  }
};
}  // namespace

//  Has a series be given another proxy before one it holds goes.
static QSurface3DSeries *cuteFollowProxy(QSurface3DSeries *self,
                                         QSurfaceDataProxy *proxy) {
  if (proxy)
    new CuteInPlaceOfRemoval(proxy, [series = QPointer(self), proxy] {
      if (!series || series->dataProxy() != proxy)
        return false;
      series->setDataProxy(new QSurfaceDataProxy);
      return true;
    });
  return self;
}
#include <QtCore/qmetatype.h>
#include <QtGraphs/QSurface3DSeries>

//  A QSurface3DSeries that Python can take functions over in. Every QSurface3DSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurface3DSeriesCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQSurface3DSeriesCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurface3DSeriesCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurface3DSeriesCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurface3DSeriesCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurface3DSeriesCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQSurface3DSeriesCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQSurface3DSeries : public QSurface3DSeries {
public:
  using QSurface3DSeries::QSurface3DSeries;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall0 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall1 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall2 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall3 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall4 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall5 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSurface3DSeriesCall6 cuteCall = reinterpret_cast<CuteQSurface3DSeriesCall6>(taken[6]);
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
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QSurface3DSeries::metaObject();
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
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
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
    return QSurface3DSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QSurface3DSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK16QSurface3DSeries10metaObjectEv(
    const QSurface3DSeries *self) {
  return self->metaObject();
}

//  void *QSurface3DSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN16QSurface3DSeries11qt_metacastEPKc(
    QSurface3DSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QSurface3DSeries::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN16QSurface3DSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QSurface3DSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QSurface3DSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN16QSurface3DSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QSurface3DSeries::tr(s, c, n));
}

//  QSurface3DSeries::QSurface3DSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_ZN16QSurface3DSeriesC1EP7QObject(QObject *parent) {
  auto *const made = new CuteQSurface3DSeries(parent);
  return cuteFollowProxy(made, made->dataProxy());
}

//  QSurface3DSeries::QSurface3DSeries(QSurfaceDataProxy *dataProxy, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_ZN16QSurface3DSeriesC1EP17QSurfaceDataProxyP7QObject(
    QSurfaceDataProxy *dataProxy,
    QObject *parent) {
  return cuteFollowProxy(new CuteQSurface3DSeries(dataProxy, parent), dataProxy);
}

//  QSurface3DSeries::~QSurface3DSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeriesD1Ev(QSurface3DSeries *self) {
  delete self;
}

//  void QSurface3DSeries::setDataProxy(QSurfaceDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries12setDataProxyEP17QSurfaceDataProxy(
    QSurface3DSeries *self,
    QSurfaceDataProxy *proxy) {
  self->setDataProxy(proxy);
  cuteFollowProxy(self, proxy);
}

//  QSurfaceDataProxy *QSurface3DSeries::dataProxy() const
extern "C" Q_DECL_EXPORT
QSurfaceDataProxy *ritual_ZNK16QSurface3DSeries9dataProxyEv(
    const QSurface3DSeries *self) {
  return self->dataProxy();
}

//  void QSurface3DSeries::setSelectedPoint(QPoint position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries16setSelectedPointE6QPoint(
    QSurface3DSeries *self,
    const QPoint *position) {
  self->setSelectedPoint(*position);
}

//  QPoint QSurface3DSeries::selectedPoint() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK16QSurface3DSeries13selectedPointEv(
    const QSurface3DSeries *self) {
  return new QPoint(self->selectedPoint());
}

//  QPoint QSurface3DSeries::invalidSelectionPosition()
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZN16QSurface3DSeries24invalidSelectionPositionEv() {
  return new QPoint(QSurface3DSeries::invalidSelectionPosition());
}

//  void QSurface3DSeries::setShading(const QSurface3DSeries::Shading
//      shading)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10setShadingENS_7ShadingE(
    QSurface3DSeries *self,
    const QSurface3DSeries::Shading *shading) {
  self->setShading(*shading);
}

//  QSurface3DSeries::Shading QSurface3DSeries::shading() const
extern "C" Q_DECL_EXPORT
QSurface3DSeries::Shading ritual_ZNK16QSurface3DSeries7shadingEv(
    const QSurface3DSeries *self) {
  return self->shading();
}

//  void QSurface3DSeries::setDrawMode(QSurface3DSeries::DrawFlags mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries11setDrawModeE6QFlagsINS_8DrawFlagEE(
    QSurface3DSeries *self,
    int mode) {
  self->setDrawMode(QFlags<QSurface3DSeries::DrawFlag>::fromInt(mode));
}

//  QSurface3DSeries::DrawFlags QSurface3DSeries::drawMode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QSurface3DSeries8drawModeEv(const QSurface3DSeries *self) {
  return static_cast<int>(self->drawMode().toInt());
}

//  bool QSurface3DSeries::isFlatShadingSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSurface3DSeries22isFlatShadingSupportedEv(
    const QSurface3DSeries *self) {
  return self->isFlatShadingSupported();
}

//  void QSurface3DSeries::setTexture(const QImage &texture)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10setTextureERK6QImage(
    QSurface3DSeries *self,
    const QImage *texture) {
  self->setTexture(*texture);
}

//  QImage QSurface3DSeries::texture() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK16QSurface3DSeries7textureEv(
    const QSurface3DSeries *self) {
  return new QImage(self->texture());
}

//  void QSurface3DSeries::setTextureFile(const QString &filename)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries14setTextureFileERK7QString(
    QSurface3DSeries *self,
    const QString *filename) {
  self->setTextureFile(*filename);
}

//  QString QSurface3DSeries::textureFile() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QSurface3DSeries11textureFileEv(
    const QSurface3DSeries *self) {
  return new QString(self->textureFile());
}

//  void QSurface3DSeries::setWireframeColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries17setWireframeColorE6QColor(
    QSurface3DSeries *self,
    const QColor *color) {
  self->setWireframeColor(*color);
}

//  QColor QSurface3DSeries::wireframeColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK16QSurface3DSeries14wireframeColorEv(
    const QSurface3DSeries *self) {
  return new QColor(self->wireframeColor());
}

//  void QSurface3DSeries::setRowsSanitized(bool sanitized)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries16setRowsSanitizedEb(
    QSurface3DSeries *self,
    bool sanitized) {
  self->setRowsSanitized(sanitized);
}

//  bool QSurface3DSeries::rowsSanitized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QSurface3DSeries13rowsSanitizedEv(
    const QSurface3DSeries *self) {
  return self->rowsSanitized();
}

//  void QSurface3DSeries::setDataArray(const QSurfaceDataArray
//      &newDataArray)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries12setDataArrayERK5QListIS0_I16QSurfaceDataItemEE(
    QSurface3DSeries *self,
    const QList<QList<QSurfaceDataItem>> *newDataArray) {
  self->setDataArray(*newDataArray);
}

//  void QSurface3DSeries::clearRow(qsizetype rowIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries8clearRowEx(
    QSurface3DSeries *self,
    qsizetype rowIndex) {
  self->clearRow(rowIndex);
}

//  void QSurface3DSeries::clearArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10clearArrayEv(QSurface3DSeries *self) {
  self->clearArray();
}

//  const QSurfaceDataArray &QSurface3DSeries::dataArray() const
extern "C" Q_DECL_EXPORT
QList<QList<QSurfaceDataItem>> *ritual_ZNKR16QSurface3DSeries9dataArrayEv(
    const QSurface3DSeries *self) {
  return new QList<QList<QSurfaceDataItem>>(self->dataArray());
}

//  void QSurface3DSeries::setAxisX(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries8setAxisXEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisX(axis);
}

//  void QSurface3DSeries::setAxisY(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries8setAxisYEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisY(axis);
}

//  void QSurface3DSeries::setAxisZ(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries8setAxisZEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->setAxisZ(axis);
}

//  QValue3DAxis *QSurface3DSeries::axisX() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QSurface3DSeries5axisXEv(
    const QSurface3DSeries *self) {
  return self->axisX();
}

//  QValue3DAxis *QSurface3DSeries::axisY() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QSurface3DSeries5axisYEv(
    const QSurface3DSeries *self) {
  return self->axisY();
}

//  QValue3DAxis *QSurface3DSeries::axisZ() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK16QSurface3DSeries5axisZEv(
    const QSurface3DSeries *self) {
  return self->axisZ();
}

//  void QSurface3DSeries::resetAxisX()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10resetAxisXEv(QSurface3DSeries *self) {
  self->resetAxisX();
}

//  void QSurface3DSeries::resetAxisY()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10resetAxisYEv(QSurface3DSeries *self) {
  self->resetAxisY();
}

//  void QSurface3DSeries::resetAxisZ()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries10resetAxisZEv(QSurface3DSeries *self) {
  self->resetAxisZ();
}

//  void QSurface3DSeries::dataProxyChanged(QSurfaceDataProxy *proxy)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries16dataProxyChangedEP17QSurfaceDataProxy(
    QSurface3DSeries *self,
    QSurfaceDataProxy *proxy) {
  self->dataProxyChanged(proxy);
}

//  void QSurface3DSeries::selectedPointChanged(QPoint position)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries20selectedPointChangedE6QPoint(
    QSurface3DSeries *self,
    const QPoint *position) {
  self->selectedPointChanged(*position);
}

//  void QSurface3DSeries::flatShadingSupportedChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries27flatShadingSupportedChangedEb(
    QSurface3DSeries *self,
    bool enabled) {
  self->flatShadingSupportedChanged(enabled);
}

//  void QSurface3DSeries::drawModeChanged(QSurface3DSeries::DrawFlags mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries15drawModeChangedE6QFlagsINS_8DrawFlagEE(
    QSurface3DSeries *self,
    int mode) {
  self->drawModeChanged(QFlags<QSurface3DSeries::DrawFlag>::fromInt(mode));
}

//  void QSurface3DSeries::textureChanged(const QImage &image)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries14textureChangedERK6QImage(
    QSurface3DSeries *self,
    const QImage *image) {
  self->textureChanged(*image);
}

//  void QSurface3DSeries::textureFileChanged(const QString &filename)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries18textureFileChangedERK7QString(
    QSurface3DSeries *self,
    const QString *filename) {
  self->textureFileChanged(*filename);
}

//  void QSurface3DSeries::wireframeColorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries21wireframeColorChangedE6QColor(
    QSurface3DSeries *self,
    const QColor *color) {
  self->wireframeColorChanged(*color);
}

//  void QSurface3DSeries::dataArrayChanged(const QSurfaceDataArray &array)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries16dataArrayChangedERK5QListIS0_I16QSurfaceDataItemEE(
    QSurface3DSeries *self,
    const QList<QList<QSurfaceDataItem>> *array) {
  self->dataArrayChanged(*array);
}

//  void QSurface3DSeries::shadingChanged(const Shading shading)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries14shadingChangedENS_7ShadingE(
    QSurface3DSeries *self,
    const QSurface3DSeries::Shading *shading) {
  self->shadingChanged(*shading);
}

//  void QSurface3DSeries::rowsSanitizedChanged(bool newRowsSanitized)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries20rowsSanitizedChangedEb(
    QSurface3DSeries *self,
    bool newRowsSanitized) {
  self->rowsSanitizedChanged(newRowsSanitized);
}

//  void QSurface3DSeries::axisXChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries12axisXChangedEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->axisXChanged(axis);
}

//  void QSurface3DSeries::axisYChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries12axisYChangedEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->axisYChanged(axis);
}

//  void QSurface3DSeries::axisZChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSurface3DSeries12axisZChangedEP12QValue3DAxis(
    QSurface3DSeries *self,
    QValue3DAxis *axis) {
  self->axisZChanged(axis);
}

//  a Python function taken by a CuteQSurface3DSeries, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSurface3DSeries(
    QSurface3DSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSurface3DSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QSurface3DSeries, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QSurface3DSeries() {
  return &QSurface3DSeries::staticMetaObject;
}

//  QList<QSurface3DSeries *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSurface3DSeries *> *ritual_list_make_QSurface3DSeries_ptr() {
  return new QList<QSurface3DSeries *>();
}

//  void QList<QSurface3DSeries *>::append(const QSurface3DSeries * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSurface3DSeries_ptr(
    QList<QSurface3DSeries *> *self,
    QSurface3DSeries *element) {
  self->append(element);
}

//  qsizetype QList<QSurface3DSeries *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSurface3DSeries_ptr(
    const QList<QSurface3DSeries *> *self) {
  return self->size();
}

//  const QSurface3DSeries * &QList<QSurface3DSeries *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSurface3DSeries *ritual_list_at_QSurface3DSeries_ptr(
    const QList<QSurface3DSeries *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSurface3DSeries *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSurface3DSeries_ptr(QList<QSurface3DSeries *> *self) {
  delete self;
}

//  the QMetaType of QList<QSurface3DSeries *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSurface3DSeries_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSurface3DSeries *>>());
}

//  the QMetaSequence of QList<QSurface3DSeries *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSurface3DSeries_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSurface3DSeries *>>());
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_surface3d))
