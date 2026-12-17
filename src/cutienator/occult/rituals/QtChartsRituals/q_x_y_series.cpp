//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qxyseries.h, Qt 6.12.0. Changes made here are lost, save the 8
//  rituals of the map QXYSeries::PointsConfigurationHash,
//  ritual_map_make_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant
//  and its 7 neighbours at the end of the file, written by hand on
//  2026-12-07 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtCharts/qxyseries.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtGui/qimage.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>
#include <QtCore/QPair>
#include <QtCharts/QXYSeries>
#include <QtCore/QVariant>
#include <QtCore/QHash>

//  A QXYSeries that Python can take functions over in. Every QXYSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQXYSeriesCall0)(const void *, const QPen *, int *);
typedef void (*CuteQXYSeriesCall1)(const void *, const QBrush *, int *);
typedef void (*CuteQXYSeriesCall2)(const void *, const QColor *, int *);
typedef const QColor * (*CuteQXYSeriesCall3)(const void *, int *);
typedef int (*CuteQXYSeriesCall4)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQXYSeriesCall5)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQXYSeriesCall6)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYSeriesCall7)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYSeriesCall8)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYSeriesCall9)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYSeriesCall10)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQXYSeriesCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQXYSeries : public QXYSeries {
public:
  using QXYSeries::QXYSeries;
  void *taken[12] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN9QXYSeries6setPenERK4QPen")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QXYSeries8setBrushERK6QBrush")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN9QXYSeries8setColorERK6QColor")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK9QXYSeries5colorEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
      taken[4] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QXYSeries::setPen(const QPen &pen)
  void setPen(const QPen &pen) override {
    if (taken[0]) {
      int handled = 0;
      CuteQXYSeriesCall0 call = reinterpret_cast<CuteQXYSeriesCall0>(taken[0]);
      call(this, &pen, &handled);
      if (handled) return;
    }
    QXYSeries::setPen(pen);
  }

  //  void QXYSeries::setBrush(const QBrush &brush)
  void setBrush(const QBrush &brush) override {
    if (taken[1]) {
      int handled = 0;
      CuteQXYSeriesCall1 call = reinterpret_cast<CuteQXYSeriesCall1>(taken[1]);
      call(this, &brush, &handled);
      if (handled) return;
    }
    QXYSeries::setBrush(brush);
  }

  //  void QXYSeries::setColor(const QColor &color)
  void setColor(const QColor &color) override {
    if (taken[2]) {
      int handled = 0;
      CuteQXYSeriesCall2 call = reinterpret_cast<CuteQXYSeriesCall2>(taken[2]);
      call(this, &color, &handled);
      if (handled) return;
    }
    QXYSeries::setColor(color);
  }

  //  QColor QXYSeries::color() const
  QColor color() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQXYSeriesCall3 call = reinterpret_cast<CuteQXYSeriesCall3>(taken[3]);
      const QColor * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QXYSeries::color();
  }

  //  SeriesType QAbstractSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[4]) {
      int handled = 0;
      CuteQXYSeriesCall4 call = reinterpret_cast<CuteQXYSeriesCall4>(taken[4]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAbstractSeries::SeriesType>(given);
    }
    return {};
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQXYSeriesCall5 call = reinterpret_cast<CuteQXYSeriesCall5>(taken[5]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQXYSeriesCall6 call = reinterpret_cast<CuteQXYSeriesCall6>(taken[6]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      CuteQXYSeriesCall7 call = reinterpret_cast<CuteQXYSeriesCall7>(taken[7]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      CuteQXYSeriesCall8 call = reinterpret_cast<CuteQXYSeriesCall8>(taken[8]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      CuteQXYSeriesCall9 call = reinterpret_cast<CuteQXYSeriesCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[10]) {
      int handled = 0;
      CuteQXYSeriesCall10 call = reinterpret_cast<CuteQXYSeriesCall10>(taken[10]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int handled = 0;
      CuteQXYSeriesCall11 call = reinterpret_cast<CuteQXYSeriesCall11>(taken[11]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QXYSeries::metaObject();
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
    return QXYSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QXYSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QXYSeries10metaObjectEv(
    const QXYSeries *self) {
  return self->metaObject();
}

//  void *QXYSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QXYSeries11qt_metacastEPKc(QXYSeries *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QXYSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QXYSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QXYSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QXYSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QXYSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QXYSeries::tr(s, c, n));
}


//  QXYSeries::~QXYSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeriesD1Ev(QXYSeries *self) {
  delete self;
}

//  void QXYSeries::append(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6appendEdd(QXYSeries *self, qreal x, qreal y) {
  self->append(x, y);
}

//  void QXYSeries::append(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6appendERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->append(*point);
}

//  void QXYSeries::append(const QList<QPointF> &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6appendERK5QListI7QPointFE(
    QXYSeries *self,
    const QList<QPointF> *points) {
  self->append(*points);
}

//  void QXYSeries::replace(qreal oldX, qreal oldY, qreal newX, qreal newY)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7replaceEdddd(
    QXYSeries *self,
    qreal oldX,
    qreal oldY,
    qreal newX,
    qreal newY) {
  self->replace(oldX, oldY, newX, newY);
}

//  void QXYSeries::replace(const QPointF &oldPoint, const QPointF &newPoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7replaceERK7QPointFS2_(
    QXYSeries *self,
    const QPointF *oldPoint,
    const QPointF *newPoint) {
  self->replace(*oldPoint, *newPoint);
}

//  void QXYSeries::replace(int index, qreal newX, qreal newY)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7replaceEidd(
    QXYSeries *self,
    int index,
    qreal newX,
    qreal newY) {
  self->replace(index, newX, newY);
}

//  void QXYSeries::replace(int index, const QPointF &newPoint)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7replaceEiRK7QPointF(
    QXYSeries *self,
    int index,
    const QPointF *newPoint) {
  self->replace(index, *newPoint);
}

//  void QXYSeries::remove(qreal x, qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6removeEdd(QXYSeries *self, qreal x, qreal y) {
  self->remove(x, y);
}

//  void QXYSeries::remove(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6removeERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->remove(*point);
}

//  void QXYSeries::remove(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6removeEi(QXYSeries *self, int index) {
  self->remove(index);
}

//  void QXYSeries::removePoints(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries12removePointsEii(
    QXYSeries *self,
    int index,
    int count) {
  self->removePoints(index, count);
}

//  void QXYSeries::insert(int index, const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6insertEiRK7QPointF(
    QXYSeries *self,
    int index,
    const QPointF *point) {
  self->insert(index, *point);
}

//  void QXYSeries::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries5clearEv(QXYSeries *self) {
  self->clear();
}

//  int QXYSeries::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QXYSeries5countEv(const QXYSeries *self) {
  return self->count();
}

//  QList<QPointF> QXYSeries::points() const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK9QXYSeries6pointsEv(const QXYSeries *self) {
  return new QList<QPointF>(self->points());
}

#if QT_DEPRECATED_SINCE(6, 0)
//  QList<QPointF> QXYSeries::pointsVector() const
extern "C" Q_DECL_EXPORT
QList<QPointF> *ritual_ZNK9QXYSeries12pointsVectorEv(const QXYSeries *self) {
  return new QList<QPointF>(self->pointsVector());
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  const QPointF &QXYSeries::at(int index) const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK9QXYSeries2atEi(const QXYSeries *self, int index) {
  return new QPointF(self->at(index));
}

//  QXYSeries &QXYSeries::operator<<(const QPointF &point)
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZN9QXYSerieslsERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  return &(self->operator<<(*point));
}

//  QXYSeries &QXYSeries::operator<<(const QList<QPointF> &points)
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZN9QXYSerieslsERK5QListI7QPointFE(
    QXYSeries *self,
    const QList<QPointF> *points) {
  return &(self->operator<<(*points));
}

//  void QXYSeries::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6setPenERK4QPen(QXYSeries *self, const QPen *pen) {
  self->setPen(*pen);
}

//  QPen QXYSeries::pen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK9QXYSeries3penEv(const QXYSeries *self) {
  return new QPen(self->pen());
}

//  void QXYSeries::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries8setBrushERK6QBrush(
    QXYSeries *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  QBrush QXYSeries::brush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK9QXYSeries5brushEv(const QXYSeries *self) {
  return new QBrush(self->brush());
}

//  void QXYSeries::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries8setColorERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->setColor(*color);
}

//  QColor QXYSeries::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QXYSeries5colorEv(const QXYSeries *self) {
  return new QColor(self->color());
}

//  void QXYSeries::setSelectedColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries16setSelectedColorERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->setSelectedColor(*color);
}

//  QColor QXYSeries::selectedColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QXYSeries13selectedColorEv(const QXYSeries *self) {
  return new QColor(self->selectedColor());
}

//  void QXYSeries::setPointsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries16setPointsVisibleEb(QXYSeries *self, bool visible) {
  self->setPointsVisible(visible);
}

//  bool QXYSeries::pointsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QXYSeries13pointsVisibleEv(const QXYSeries *self) {
  return self->pointsVisible();
}

//  void QXYSeries::setPointLabelsFormat(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries20setPointLabelsFormatERK7QString(
    QXYSeries *self,
    const QString *format) {
  self->setPointLabelsFormat(*format);
}

//  QString QXYSeries::pointLabelsFormat() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QXYSeries17pointLabelsFormatEv(const QXYSeries *self) {
  return new QString(self->pointLabelsFormat());
}

//  void QXYSeries::setPointLabelsVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21setPointLabelsVisibleEb(
    QXYSeries *self,
    bool visible) {
  self->setPointLabelsVisible(visible);
}

//  bool QXYSeries::pointLabelsVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QXYSeries18pointLabelsVisibleEv(const QXYSeries *self) {
  return self->pointLabelsVisible();
}

//  void QXYSeries::setPointLabelsFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries18setPointLabelsFontERK5QFont(
    QXYSeries *self,
    const QFont *font) {
  self->setPointLabelsFont(*font);
}

//  QFont QXYSeries::pointLabelsFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK9QXYSeries15pointLabelsFontEv(const QXYSeries *self) {
  return new QFont(self->pointLabelsFont());
}

//  void QXYSeries::setPointLabelsColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries19setPointLabelsColorERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->setPointLabelsColor(*color);
}

//  QColor QXYSeries::pointLabelsColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QXYSeries16pointLabelsColorEv(const QXYSeries *self) {
  return new QColor(self->pointLabelsColor());
}

//  void QXYSeries::setPointLabelsClipping(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries22setPointLabelsClippingEb(
    QXYSeries *self,
    bool enabled) {
  self->setPointLabelsClipping(enabled);
}

//  bool QXYSeries::pointLabelsClipping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QXYSeries19pointLabelsClippingEv(const QXYSeries *self) {
  return self->pointLabelsClipping();
}

//  void QXYSeries::replace(const QList<QPointF> &points)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7replaceERK5QListI7QPointFE(
    QXYSeries *self,
    const QList<QPointF> *points) {
  self->replace(*points);
}

//  bool QXYSeries::isPointSelected(int index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QXYSeries15isPointSelectedEi(QXYSeries *self, int index) {
  return self->isPointSelected(index);
}

//  void QXYSeries::selectPoint(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries11selectPointEi(QXYSeries *self, int index) {
  self->selectPoint(index);
}

//  void QXYSeries::deselectPoint(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries13deselectPointEi(QXYSeries *self, int index) {
  self->deselectPoint(index);
}

//  void QXYSeries::setPointSelected(int index, bool selected)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries16setPointSelectedEib(
    QXYSeries *self,
    int index,
    bool selected) {
  self->setPointSelected(index, selected);
}

//  void QXYSeries::selectAllPoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries15selectAllPointsEv(QXYSeries *self) {
  self->selectAllPoints();
}

//  void QXYSeries::deselectAllPoints()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries17deselectAllPointsEv(QXYSeries *self) {
  self->deselectAllPoints();
}

//  void QXYSeries::selectPoints(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries12selectPointsERK5QListIiE(
    QXYSeries *self,
    const QList<int> *indexes) {
  self->selectPoints(*indexes);
}

//  void QXYSeries::deselectPoints(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries14deselectPointsERK5QListIiE(
    QXYSeries *self,
    const QList<int> *indexes) {
  self->deselectPoints(*indexes);
}

//  void QXYSeries::toggleSelection(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries15toggleSelectionERK5QListIiE(
    QXYSeries *self,
    const QList<int> *indexes) {
  self->toggleSelection(*indexes);
}

//  QList<int> QXYSeries::selectedPoints() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK9QXYSeries14selectedPointsEv(const QXYSeries *self) {
  return new QList<int>(self->selectedPoints());
}

//  void QXYSeries::setLightMarker(const QImage &lightMarker)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries14setLightMarkerERK6QImage(
    QXYSeries *self,
    const QImage *lightMarker) {
  self->setLightMarker(*lightMarker);
}

//  const QImage &QXYSeries::lightMarker() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK9QXYSeries11lightMarkerEv(const QXYSeries *self) {
  return new QImage(self->lightMarker());
}

//  void QXYSeries::setSelectedLightMarker(const QImage &selectedLightMarker)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries22setSelectedLightMarkerERK6QImage(
    QXYSeries *self,
    const QImage *selectedLightMarker) {
  self->setSelectedLightMarker(*selectedLightMarker);
}

//  const QImage &QXYSeries::selectedLightMarker() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK9QXYSeries19selectedLightMarkerEv(const QXYSeries *self) {
  return new QImage(self->selectedLightMarker());
}

//  void QXYSeries::setMarkerSize(qreal size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries13setMarkerSizeEd(QXYSeries *self, qreal size) {
  self->setMarkerSize(size);
}

//  qreal QXYSeries::markerSize() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QXYSeries10markerSizeEv(const QXYSeries *self) {
  return self->markerSize();
}

//  void QXYSeries::setBestFitLineVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21setBestFitLineVisibleEb(
    QXYSeries *self,
    bool visible) {
  self->setBestFitLineVisible(visible);
}

//  bool QXYSeries::bestFitLineVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QXYSeries18bestFitLineVisibleEv(const QXYSeries *self) {
  return self->bestFitLineVisible();
}

//  QPair<qreal, qreal> QXYSeries::bestFitLineEquation(bool &ok) const
extern "C" Q_DECL_EXPORT
QPair<qreal, qreal> *ritual_ZNK9QXYSeries19bestFitLineEquationERb(
    const QXYSeries *self,
    bool *ok) {
  return new QPair<qreal, qreal>(self->bestFitLineEquation(*ok));
}

//  void QXYSeries::setBestFitLinePen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries17setBestFitLinePenERK4QPen(
    QXYSeries *self,
    const QPen *pen) {
  self->setBestFitLinePen(*pen);
}

//  QPen QXYSeries::bestFitLinePen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK9QXYSeries14bestFitLinePenEv(const QXYSeries *self) {
  return new QPen(self->bestFitLinePen());
}

//  void QXYSeries::setBestFitLineColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries19setBestFitLineColorERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->setBestFitLineColor(*color);
}

//  QColor QXYSeries::bestFitLineColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QXYSeries16bestFitLineColorEv(const QXYSeries *self) {
  return new QColor(self->bestFitLineColor());
}

//  void QXYSeries::clearPointConfiguration(const int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries23clearPointConfigurationEi(
    QXYSeries *self,
    int index) {
  self->clearPointConfiguration(index);
}

//  void QXYSeries::clearPointConfiguration(const int index, const
//      PointConfiguration key)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries23clearPointConfigurationEiNS_18PointConfigurationE(
    QXYSeries *self,
    int index,
    const QXYSeries::PointConfiguration *key) {
  self->clearPointConfiguration(index, *key);
}

//  void QXYSeries::clearPointsConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries24clearPointsConfigurationEv(QXYSeries *self) {
  self->clearPointsConfiguration();
}

//  void QXYSeries::clearPointsConfiguration(const PointConfiguration key)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries24clearPointsConfigurationENS_18PointConfigurationE(
    QXYSeries *self,
    const QXYSeries::PointConfiguration *key) {
  self->clearPointsConfiguration(*key);
}

//  void QXYSeries::setPointConfiguration(const int index, const
//      QHash<PointConfiguration, QVariant> &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21setPointConfigurationEiRK5QHashINS_18PointConfigurationE8QVariantE(
    QXYSeries *self,
    int index,
    const QHash<QXYSeries::PointConfiguration, QVariant> *configuration) {
  self->setPointConfiguration(index, *configuration);
}

//  void QXYSeries::setPointConfiguration(const int index, const
//      PointConfiguration key, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21setPointConfigurationEiNS_18PointConfigurationERK8QVariant(
    QXYSeries *self,
    int index,
    const QXYSeries::PointConfiguration *key,
    const QVariant *value) {
  self->setPointConfiguration(index, *key, *value);
}

//  void QXYSeries::setPointsConfiguration(const QHash<int,
//      QHash<QXYSeries::PointConfiguration, QVariant>> &pointsConfiguration)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries22setPointsConfigurationERK5QHashIiS0_INS_18PointConfigurationE8QVariantEE(
    QXYSeries *self,
    const QHash<int, QHash<QXYSeries::PointConfiguration, QVariant>> *pointsConfiguration) {
  self->setPointsConfiguration(*pointsConfiguration);
}

//  QHash<PointConfiguration, QVariant> QXYSeries::pointConfiguration(const
//      int index) const
extern "C" Q_DECL_EXPORT
QHash<QXYSeries::PointConfiguration, QVariant> *ritual_ZNK9QXYSeries18pointConfigurationEi(
    const QXYSeries *self,
    int index) {
  return new QHash<QXYSeries::PointConfiguration, QVariant>(
      self->pointConfiguration(
          index));
}

//  PointsConfigurationHash QXYSeries::pointsConfiguration() const
extern "C" Q_DECL_EXPORT
QXYSeries::PointsConfigurationHash *ritual_ZNK9QXYSeries19pointsConfigurationEv(
    const QXYSeries *self) {
  return new QXYSeries::PointsConfigurationHash(self->pointsConfiguration());
}

//  void QXYSeries::sizeBy(const QList<qreal> &sourceData, const qreal
//      minSize, const qreal maxSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries6sizeByERK5QListIdEdd(
    QXYSeries *self,
    const QList<qreal> *sourceData,
    qreal minSize,
    qreal maxSize) {
  self->sizeBy(*sourceData, minSize, maxSize);
}

//  void QXYSeries::colorBy(const QList<qreal> &sourceData, const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7colorByERK5QListIdERK15QLinearGradient(
    QXYSeries *self,
    const QList<qreal> *sourceData,
    const QLinearGradient *gradient) {
  self->colorBy(*sourceData, *gradient);
}

//  void QXYSeries::clicked(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7clickedERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->clicked(*point);
}

//  void QXYSeries::hovered(const QPointF &point, bool state)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7hoveredERK7QPointFb(
    QXYSeries *self,
    const QPointF *point,
    bool state) {
  self->hovered(*point, state);
}

//  void QXYSeries::pressed(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries7pressedERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->pressed(*point);
}

//  void QXYSeries::released(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries8releasedERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->released(*point);
}

//  void QXYSeries::doubleClicked(const QPointF &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries13doubleClickedERK7QPointF(
    QXYSeries *self,
    const QPointF *point) {
  self->doubleClicked(*point);
}

//  void QXYSeries::pointReplaced(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries13pointReplacedEi(QXYSeries *self, int index) {
  self->pointReplaced(index);
}

//  void QXYSeries::pointRemoved(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries12pointRemovedEi(QXYSeries *self, int index) {
  self->pointRemoved(index);
}

//  void QXYSeries::pointAdded(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries10pointAddedEi(QXYSeries *self, int index) {
  self->pointAdded(index);
}

//  void QXYSeries::colorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries12colorChangedE6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->colorChanged(*color);
}

//  void QXYSeries::selectedColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries20selectedColorChangedERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->selectedColorChanged(*color);
}

//  void QXYSeries::pointsReplaced()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries14pointsReplacedEv(QXYSeries *self) {
  self->pointsReplaced();
}

//  void QXYSeries::pointLabelsFormatChanged(const QString &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries24pointLabelsFormatChangedERK7QString(
    QXYSeries *self,
    const QString *format) {
  self->pointLabelsFormatChanged(*format);
}

//  void QXYSeries::pointLabelsVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries28pointLabelsVisibilityChangedEb(
    QXYSeries *self,
    bool visible) {
  self->pointLabelsVisibilityChanged(visible);
}

//  void QXYSeries::pointLabelsFontChanged(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries22pointLabelsFontChangedERK5QFont(
    QXYSeries *self,
    const QFont *font) {
  self->pointLabelsFontChanged(*font);
}

//  void QXYSeries::pointLabelsColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries23pointLabelsColorChangedERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->pointLabelsColorChanged(*color);
}

//  void QXYSeries::pointLabelsClippingChanged(bool clipping)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries26pointLabelsClippingChangedEb(
    QXYSeries *self,
    bool clipping) {
  self->pointLabelsClippingChanged(clipping);
}

//  void QXYSeries::pointsRemoved(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries13pointsRemovedEii(
    QXYSeries *self,
    int index,
    int count) {
  self->pointsRemoved(index, count);
}

//  void QXYSeries::penChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries10penChangedERK4QPen(
    QXYSeries *self,
    const QPen *pen) {
  self->penChanged(*pen);
}

//  void QXYSeries::selectedPointsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21selectedPointsChangedEv(QXYSeries *self) {
  self->selectedPointsChanged();
}

//  void QXYSeries::lightMarkerChanged(const QImage &lightMarker)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries18lightMarkerChangedERK6QImage(
    QXYSeries *self,
    const QImage *lightMarker) {
  self->lightMarkerChanged(*lightMarker);
}

//  void QXYSeries::selectedLightMarkerChanged(const QImage
//      &selectedLightMarker)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries26selectedLightMarkerChangedERK6QImage(
    QXYSeries *self,
    const QImage *selectedLightMarker) {
  self->selectedLightMarkerChanged(*selectedLightMarker);
}

//  void QXYSeries::bestFitLineVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries28bestFitLineVisibilityChangedEb(
    QXYSeries *self,
    bool visible) {
  self->bestFitLineVisibilityChanged(visible);
}

//  void QXYSeries::bestFitLinePenChanged(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries21bestFitLinePenChangedERK4QPen(
    QXYSeries *self,
    const QPen *pen) {
  self->bestFitLinePenChanged(*pen);
}

//  void QXYSeries::bestFitLineColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries23bestFitLineColorChangedERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->bestFitLineColorChanged(*color);
}

//  void QXYSeries::pointsConfigurationChanged(const
//      QXYSeries::PointsConfigurationHash &configuration)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries26pointsConfigurationChangedERK5QHashIiS0_INS_18PointConfigurationE8QVariantEE(
    QXYSeries *self,
    const QXYSeries::PointsConfigurationHash *configuration) {
  self->pointsConfigurationChanged(*configuration);
}

//  void QXYSeries::markerSizeChanged(qreal size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QXYSeries17markerSizeChangedEd(QXYSeries *self, qreal size) {
  self->markerSizeChanged(size);
}



//  a Python function taken by a CuteQXYSeries, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXYSeries(QXYSeries *self, const char *key, void *call) {
  return static_cast<CuteQXYSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QXYSeries, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QXYSeries() {
  return &QXYSeries::staticMetaObject;
}

//  void QXYSeries::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QXYSeries6setPenERK4QPen(
    QXYSeries *self,
    const QPen *pen) {
  self->QXYSeries::setPen(*pen);
}

//  void QXYSeries::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QXYSeries8setBrushERK6QBrush(
    QXYSeries *self,
    const QBrush *brush) {
  self->QXYSeries::setBrush(*brush);
}

//  void QXYSeries::setColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QXYSeries8setColorERK6QColor(
    QXYSeries *self,
    const QColor *color) {
  self->QXYSeries::setColor(*color);
}

//  QColor QXYSeries::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_own_ZNK9QXYSeries5colorEv(const QXYSeries *self) {
  return new QColor(self->QXYSeries::color());
}

//  a QList<int> a ritual of QXYSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeries__QList_int(QList<int> *self) {
  delete self;
}

//  a QPair<qreal, qreal> a ritual of QXYSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeries__QPair_qreal_qreal(QPair<qreal, qreal> *self) {
  delete self;
}

//  a QHash<QXYSeries::PointConfiguration, QVariant> a ritual of QXYSeries
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeries__QHash_QXYSeries_PointConfiguration_QVariant(
    QHash<QXYSeries::PointConfiguration, QVariant> *self) {
  delete self;
}

//  a QXYSeries::PointsConfigurationHash a ritual of QXYSeries gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QXYSeries__QXYSeries_PointsConfigurationHash(
    QXYSeries::PointsConfigurationHash *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QXYSeries::PointConfiguration, QVariant>:
//      QHash<QXYSeries::PointConfiguration, QVariant>()
extern "C" Q_DECL_EXPORT
QHash<QXYSeries::PointConfiguration, QVariant> *ritual_map_make_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QHash<QXYSeries::PointConfiguration, QVariant>();
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: insert(const Key &key,
//      const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QXYSeries__PointConfiguration_QVariant(
    QHash<QXYSeries::PointConfiguration, QVariant> *self,
    QXYSeries::PointConfiguration key,
    const QVariant *value) {
  self->insert(key, *value);
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QXYSeries__PointConfiguration_QVariant(
    const QHash<QXYSeries::PointConfiguration, QVariant> *self) {
  return self->size();
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: the key at a place
extern "C" Q_DECL_EXPORT
QXYSeries::PointConfiguration ritual_map_key_QHash_QXYSeries__PointConfiguration_QVariant(
    const QHash<QXYSeries::PointConfiguration, QVariant> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: the value at a place
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_value_QHash_QXYSeries__PointConfiguration_QVariant(
    const QHash<QXYSeries::PointConfiguration, QVariant> *self,
    long long index) {
  return new QVariant(*std::next(self->constBegin(), index));
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: contains(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QXYSeries__PointConfiguration_QVariant(
    const QHash<QXYSeries::PointConfiguration, QVariant> *self,
    QXYSeries::PointConfiguration key) {
  return self->contains(key);
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: value(const Key &key)
//      const
extern "C" Q_DECL_EXPORT
QVariant *ritual_map_get_QHash_QXYSeries__PointConfiguration_QVariant(
    const QHash<QXYSeries::PointConfiguration, QVariant> *self,
    QXYSeries::PointConfiguration key) {
  return new QVariant(self->value(key));
}

//  QHash<QXYSeries::PointConfiguration, QVariant>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QXYSeries__PointConfiguration_QVariant(
    QHash<QXYSeries::PointConfiguration, QVariant> *self) {
  delete self;
}

//  Written by hand on 2026-12-07: the rituals of the map
//  QXYSeries::PointsConfigurationHash, Qt's name for QHash<int,
//  QHash<QXYSeries::PointConfiguration, QVariant>>, which the cute class's
//  'pointsConfiguration' gives and 'setPointsConfiguration' and
//  'pointsConfigurationChanged' take (its 'QHash[int,
//  QHash[QXYSeries.PointConfiguration, QVariant]]'). Written as
//  RitualGenerator's MapExpert writes those of other maps; a value is a map
//  of Qt, handed over and given back as a copy, as MapExpert hands a value
//  of a class.

//  PointsConfigurationHash: QHash()
extern "C" Q_DECL_EXPORT
QXYSeries::PointsConfigurationHash *
ritual_map_make_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QXYSeries::PointsConfigurationHash();
}

//  PointsConfigurationHash: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    QXYSeries::PointsConfigurationHash *self,
    int key,
    const QHash<QXYSeries::PointConfiguration, QVariant> *value) {
  self->insert(key, *value);
}

//  PointsConfigurationHash: size() const
extern "C" Q_DECL_EXPORT
long long
ritual_map_size_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    const QXYSeries::PointsConfigurationHash *self) {
  return self->size();
}

//  PointsConfigurationHash: the key at a place
extern "C" Q_DECL_EXPORT
int ritual_map_key_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    const QXYSeries::PointsConfigurationHash *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  PointsConfigurationHash: the value at a place
extern "C" Q_DECL_EXPORT
QHash<QXYSeries::PointConfiguration, QVariant> *
ritual_map_value_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    const QXYSeries::PointsConfigurationHash *self,
    long long index) {
  return new QHash<QXYSeries::PointConfiguration, QVariant>(
      *std::next(self->constBegin(), index));
}

//  PointsConfigurationHash: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    const QXYSeries::PointsConfigurationHash *self,
    int key) {
  return self->contains(key);
}

//  PointsConfigurationHash: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QHash<QXYSeries::PointConfiguration, QVariant> *
ritual_map_get_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    const QXYSeries::PointsConfigurationHash *self,
    int key) {
  return new QHash<QXYSeries::PointConfiguration, QVariant>(
      self->value(key));
}

//  PointsConfigurationHash: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant(
    QXYSeries::PointsConfigurationHash *self) {
  delete self;
}

//  the QMetaType of QHash<int, QHash<QXYSeries::PointConfiguration,
//      QVariant>>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *
ritual_map_meta_type_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QMetaType(QMetaType::fromType<
      QHash<int, QHash<QXYSeries::PointConfiguration, QVariant>>>());
}

//  the QMetaAssociation of QHash<int, QHash<QXYSeries::PointConfiguration,
//      QVariant>>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *
ritual_map_meta_association_QHash_int_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<
      QHash<int, QHash<QXYSeries::PointConfiguration, QVariant>>>());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QHash<QXYSeries::PointConfiguration, QVariant>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QMetaType(QMetaType::fromType<QHash<QXYSeries::PointConfiguration, QVariant>>());
}

//  the QMetaAssociation of QHash<QXYSeries::PointConfiguration, QVariant>,
//      as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QXYSeries__PointConfiguration_QVariant() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QXYSeries::PointConfiguration, QVariant>>());
}
