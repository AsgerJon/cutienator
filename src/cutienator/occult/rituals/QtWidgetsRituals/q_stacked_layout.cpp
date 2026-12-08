//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qstackedlayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qstackedlayout.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QStackedLayout that Python can take functions over in. Every QStackedLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQStackedLayoutCall0)(const void *, int *);
typedef void (*CuteQStackedLayoutCall1)(const void *, QLayoutItem *, int *);
typedef const QSize * (*CuteQStackedLayoutCall2)(const void *, int *);
typedef const QSize * (*CuteQStackedLayoutCall3)(const void *, int *);
typedef void * (*CuteQStackedLayoutCall4)(const void *, int, int *);
typedef void * (*CuteQStackedLayoutCall5)(const void *, int, int *);
typedef void (*CuteQStackedLayoutCall6)(const void *, const QRect *, int *);
typedef bool (*CuteQStackedLayoutCall7)(const void *, int *);
typedef int (*CuteQStackedLayoutCall8)(const void *, int, int *);
typedef int (*CuteQStackedLayoutCall9)(const void *, int *);
typedef void (*CuteQStackedLayoutCall10)(const void *, int, int *);
typedef void (*CuteQStackedLayoutCall11)(const void *, int *);
typedef const QRect * (*CuteQStackedLayoutCall12)(const void *, int *);
typedef int (*CuteQStackedLayoutCall13)(const void *, int *);
typedef const QSize * (*CuteQStackedLayoutCall14)(const void *, int *);
typedef int (*CuteQStackedLayoutCall15)(const void *, const QWidget *, int *);
typedef int (*CuteQStackedLayoutCall16)(const void *, const QLayoutItem *, int *);
typedef bool (*CuteQStackedLayoutCall17)(const void *, int *);
typedef int (*CuteQStackedLayoutCall18)(const void *, int *);
typedef void * (*CuteQStackedLayoutCall19)(const void *, QWidget *, QWidget *, int, int *);
typedef void * (*CuteQStackedLayoutCall20)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStackedLayoutCall21)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStackedLayoutCall22)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStackedLayoutCall23)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStackedLayoutCall24)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStackedLayoutCall25)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStackedLayoutCall26)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStackedLayoutCall27)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef int (*CuteQStackedLayoutCall28)(const void *, int, int *);
typedef void * (*CuteQStackedLayoutCall29)(const void *, int *);
typedef void * (*CuteQStackedLayoutCall30)(const void *, int *);
class CuteQStackedLayout : public QStackedLayout {
public:
  using QStackedLayout::QStackedLayout;
  void *taken[31] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QLayout5countEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout7addItemEP11QLayoutItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem8sizeHintEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem11minimumSizeEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout6itemAtEi")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout6takeAtEi")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem11setGeometryERK5QRect")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem17hasHeightForWidthEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem14heightForWidthEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout7spacingEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout10setSpacingEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem10invalidateEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem8geometryEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem19expandingDirectionsEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem11maximumSizeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout7indexOfEPK7QWidget")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QLayout7indexOfEPK11QLayoutItem")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem7isEmptyEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem12controlTypesEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QLayout13replaceWidgetEP7QWidgetS1_6QFlagsIN2Qt15FindChildOptionEE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem6layoutEv")) {
      taken[20] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[25] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[26] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[27] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZNK11QLayoutItem21minimumHeightForWidthEi")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem6widgetEv")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem10spacerItemEv")) {
      taken[30] = call;
      return true;
    }
    return false;
  }

  //  int QStackedLayout::count() const
  int count() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall0 cuteCall = reinterpret_cast<CuteQStackedLayoutCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStackedLayout::count();
  }

  //  void QStackedLayout::addItem(QLayoutItem *item)
  void addItem(QLayoutItem *item) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall1 cuteCall = reinterpret_cast<CuteQStackedLayoutCall1>(taken[1]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QStackedLayout::addItem(item);
  }

  //  QSize QStackedLayout::sizeHint() const
  QSize sizeHint() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall2 cuteCall = reinterpret_cast<CuteQStackedLayoutCall2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStackedLayout::sizeHint();
  }

  //  QSize QStackedLayout::minimumSize() const
  QSize minimumSize() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall3 cuteCall = reinterpret_cast<CuteQStackedLayoutCall3>(taken[3]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStackedLayout::minimumSize();
  }

  //  QLayoutItem *QStackedLayout::itemAt(int a0) const
  QLayoutItem *itemAt(int a0) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall4 cuteCall = reinterpret_cast<CuteQStackedLayoutCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QLayoutItem *>(cuteGiven);
    }
    return QStackedLayout::itemAt(a0);
  }

  //  QLayoutItem *QStackedLayout::takeAt(int a0)
  QLayoutItem *takeAt(int a0) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall5 cuteCall = reinterpret_cast<CuteQStackedLayoutCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return static_cast<QLayoutItem *>(cuteGiven);
    }
    return QStackedLayout::takeAt(a0);
  }

  //  void QStackedLayout::setGeometry(const QRect &rect)
  void setGeometry(const QRect &rect) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall6 cuteCall = reinterpret_cast<CuteQStackedLayoutCall6>(taken[6]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QStackedLayout::setGeometry(rect);
  }

  //  bool QStackedLayout::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall7 cuteCall = reinterpret_cast<CuteQStackedLayoutCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStackedLayout::hasHeightForWidth();
  }

  //  int QStackedLayout::heightForWidth(int width) const
  int heightForWidth(int width) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall8 cuteCall = reinterpret_cast<CuteQStackedLayoutCall8>(taken[8]);
      int cuteGiven = cuteCall(this, width, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStackedLayout::heightForWidth(width);
  }

  //  int QLayout::spacing() const
  int spacing() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall9 cuteCall = reinterpret_cast<CuteQStackedLayoutCall9>(taken[9]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLayout::spacing();
  }

  //  void QLayout::setSpacing(int a0)
  void setSpacing(int a0) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall10 cuteCall = reinterpret_cast<CuteQStackedLayoutCall10>(taken[10]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QLayout::setSpacing(a0);
  }

  //  void QLayout::invalidate()
  void invalidate() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall11 cuteCall = reinterpret_cast<CuteQStackedLayoutCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QLayout::invalidate();
  }

  //  QRect QLayout::geometry() const
  QRect geometry() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall12 cuteCall = reinterpret_cast<CuteQStackedLayoutCall12>(taken[12]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLayout::geometry();
  }

  //  Qt::Orientations QLayout::expandingDirections() const
  Qt::Orientations expandingDirections() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall13 cuteCall = reinterpret_cast<CuteQStackedLayoutCall13>(taken[13]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::Orientation>::fromInt(cuteGiven);
    }
    return QLayout::expandingDirections();
  }

  //  QSize QLayout::maximumSize() const
  QSize maximumSize() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall14 cuteCall = reinterpret_cast<CuteQStackedLayoutCall14>(taken[14]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QLayout::maximumSize();
  }

  //  int QLayout::indexOf(const QWidget *a0) const
  int indexOf(const QWidget *a0) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall15 cuteCall = reinterpret_cast<CuteQStackedLayoutCall15>(taken[15]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLayout::indexOf(a0);
  }

  //  int QLayout::indexOf(const QLayoutItem *a0) const
  int indexOf(const QLayoutItem *a0) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall16 cuteCall = reinterpret_cast<CuteQStackedLayoutCall16>(taken[16]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLayout::indexOf(a0);
  }

  //  bool QLayout::isEmpty() const
  bool isEmpty() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall17 cuteCall = reinterpret_cast<CuteQStackedLayoutCall17>(taken[17]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLayout::isEmpty();
  }

  //  QSizePolicy::ControlTypes QLayout::controlTypes() const
  QSizePolicy::ControlTypes controlTypes() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall18 cuteCall = reinterpret_cast<CuteQStackedLayoutCall18>(taken[18]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSizePolicy::ControlType>::fromInt(cuteGiven);
    }
    return QLayout::controlTypes();
  }

  //  QLayoutItem *QLayout::replaceWidget(QWidget *from, QWidget *to,
  //      Qt::FindChildOptions options)
  QLayoutItem *replaceWidget(
      QWidget *from,
      QWidget *to,
      Qt::FindChildOptions options) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall19 cuteCall = reinterpret_cast<CuteQStackedLayoutCall19>(taken[19]);
      void * cuteGiven = cuteCall(this, from, to, static_cast<int>(options.toInt()), &cuteHandled);
      if (cuteHandled) return static_cast<QLayoutItem *>(cuteGiven);
    }
    return QLayout::replaceWidget(from, to, options);
  }

  //  QLayout *QLayout::layout()
  QLayout *layout() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall20 cuteCall = reinterpret_cast<CuteQStackedLayoutCall20>(taken[20]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return QLayout::layout();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QLayout::childEvent(QChildEvent *e)
  void childEvent(QChildEvent *e) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall21 cuteCall = reinterpret_cast<CuteQStackedLayoutCall21>(taken[21]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QLayout::childEvent(e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall22 cuteCall = reinterpret_cast<CuteQStackedLayoutCall22>(taken[22]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall23 cuteCall = reinterpret_cast<CuteQStackedLayoutCall23>(taken[23]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall24 cuteCall = reinterpret_cast<CuteQStackedLayoutCall24>(taken[24]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall25 cuteCall = reinterpret_cast<CuteQStackedLayoutCall25>(taken[25]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall26 cuteCall = reinterpret_cast<CuteQStackedLayoutCall26>(taken[26]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall27 cuteCall = reinterpret_cast<CuteQStackedLayoutCall27>(taken[27]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  int QLayoutItem::minimumHeightForWidth(int a0) const
  int minimumHeightForWidth(int a0) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall28 cuteCall = reinterpret_cast<CuteQStackedLayoutCall28>(taken[28]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QLayoutItem::minimumHeightForWidth(a0);
  }

  //  QWidget *QLayoutItem::widget() const
  QWidget *widget() const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall29 cuteCall = reinterpret_cast<CuteQStackedLayoutCall29>(taken[29]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QLayoutItem::widget();
  }

  //  QSpacerItem *QLayoutItem::spacerItem()
  QSpacerItem *spacerItem() override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQStackedLayoutCall30 cuteCall = reinterpret_cast<CuteQStackedLayoutCall30>(taken[30]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSpacerItem *>(cuteGiven);
    }
    return QLayoutItem::spacerItem();
  }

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
    return cuteClassMeta ? cuteClassMeta : QStackedLayout::metaObject();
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
    return QStackedLayout::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QStackedLayout::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QStackedLayout10metaObjectEv(
    const QStackedLayout *self) {
  return self->metaObject();
}

//  void *QStackedLayout::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QStackedLayout11qt_metacastEPKc(
    QStackedLayout *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QStackedLayout::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QStackedLayout11qt_metacallEN11QMetaObject4CallEiPPv(
    QStackedLayout *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QStackedLayout::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QStackedLayout2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QStackedLayout::tr(s, c, n));
}

//  QStackedLayout::QStackedLayout()
extern "C" Q_DECL_EXPORT
QStackedLayout *ritual_ZN14QStackedLayoutC1Ev() {
  return new CuteQStackedLayout();
}

//  QStackedLayout::QStackedLayout(QWidget *parent)
extern "C" Q_DECL_EXPORT
QStackedLayout *ritual_ZN14QStackedLayoutC1EP7QWidget(QWidget *parent) {
  return new CuteQStackedLayout(parent);
}

//  QStackedLayout::QStackedLayout(QLayout *parentLayout)
extern "C" Q_DECL_EXPORT
QStackedLayout *ritual_ZN14QStackedLayoutC1EP7QLayout(
    QLayout *parentLayout) {
  return new CuteQStackedLayout(parentLayout);
}

//  QStackedLayout::~QStackedLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayoutD1Ev(QStackedLayout *self) {
  delete self;
}

//  int QStackedLayout::addWidget(QWidget *w)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QStackedLayout9addWidgetEP7QWidget(
    QStackedLayout *self,
    QWidget *w) {
  return self->addWidget(w);
}

//  int QStackedLayout::insertWidget(int index, QWidget *w)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QStackedLayout12insertWidgetEiP7QWidget(
    QStackedLayout *self,
    int index,
    QWidget *w) {
  return self->insertWidget(index, w);
}

//  QWidget *QStackedLayout::currentWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK14QStackedLayout13currentWidgetEv(
    const QStackedLayout *self) {
  return self->currentWidget();
}

//  int QStackedLayout::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QStackedLayout12currentIndexEv(const QStackedLayout *self) {
  return self->currentIndex();
}

//  QWidget *QStackedLayout::widget(int a0) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK14QStackedLayout6widgetEi(
    const QStackedLayout *self,
    int a0) {
  return self->widget(a0);
}

//  int QStackedLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QStackedLayout5countEv(const QStackedLayout *self) {
  return self->count();
}

//  StackingMode QStackedLayout::stackingMode() const
extern "C" Q_DECL_EXPORT
QStackedLayout::StackingMode ritual_ZNK14QStackedLayout12stackingModeEv(
    const QStackedLayout *self) {
  return self->stackingMode();
}

//  void QStackedLayout::setStackingMode(StackingMode stackingMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout15setStackingModeENS_12StackingModeE(
    QStackedLayout *self,
    QStackedLayout::StackingMode stackingMode) {
  self->setStackingMode(stackingMode);
}

//  void QStackedLayout::addItem(QLayoutItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout7addItemEP11QLayoutItem(
    QStackedLayout *self,
    QLayoutItem *item) {
  self->addItem(item);
}

//  QSize QStackedLayout::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QStackedLayout8sizeHintEv(const QStackedLayout *self) {
  return new QSize(self->sizeHint());
}

//  QSize QStackedLayout::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK14QStackedLayout11minimumSizeEv(
    const QStackedLayout *self) {
  return new QSize(self->minimumSize());
}

//  QLayoutItem *QStackedLayout::itemAt(int a0) const
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_ZNK14QStackedLayout6itemAtEi(
    const QStackedLayout *self,
    int a0) {
  return self->itemAt(a0);
}

//  QLayoutItem *QStackedLayout::takeAt(int a0)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_ZN14QStackedLayout6takeAtEi(
    QStackedLayout *self,
    int a0) {
  return self->takeAt(a0);
}

//  void QStackedLayout::setGeometry(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout11setGeometryERK5QRect(
    QStackedLayout *self,
    const QRect *rect) {
  self->setGeometry(*rect);
}

//  bool QStackedLayout::hasHeightForWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QStackedLayout17hasHeightForWidthEv(
    const QStackedLayout *self) {
  return self->hasHeightForWidth();
}

//  int QStackedLayout::heightForWidth(int width) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QStackedLayout14heightForWidthEi(
    const QStackedLayout *self,
    int width) {
  return self->heightForWidth(width);
}

//  void QStackedLayout::widgetRemoved(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout13widgetRemovedEi(
    QStackedLayout *self,
    int index) {
  self->widgetRemoved(index);
}

//  void QStackedLayout::currentChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout14currentChangedEi(
    QStackedLayout *self,
    int index) {
  self->currentChanged(index);
}

//  void QStackedLayout::widgetAdded(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout11widgetAddedEi(
    QStackedLayout *self,
    int index) {
  self->widgetAdded(index);
}

//  void QStackedLayout::setCurrentIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout15setCurrentIndexEi(
    QStackedLayout *self,
    int index) {
  self->setCurrentIndex(index);
}

//  void QStackedLayout::setCurrentWidget(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QStackedLayout16setCurrentWidgetEP7QWidget(
    QStackedLayout *self,
    QWidget *w) {
  self->setCurrentWidget(w);
}

//  a Python function taken by a CuteQStackedLayout, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStackedLayout(
    QStackedLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStackedLayout *>(self)->take(key, call);
}

//  the method list moc wrote for QStackedLayout, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QStackedLayout() {
  return &QStackedLayout::staticMetaObject;
}

//  int QStackedLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QStackedLayout5countEv(const QStackedLayout *self) {
  return self->QStackedLayout::count();
}

//  void QStackedLayout::addItem(QLayoutItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QStackedLayout7addItemEP11QLayoutItem(
    QStackedLayout *self,
    QLayoutItem *item) {
  self->QStackedLayout::addItem(item);
}

//  QSize QStackedLayout::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK14QStackedLayout8sizeHintEv(
    const QStackedLayout *self) {
  return new QSize(self->QStackedLayout::sizeHint());
}

//  QSize QStackedLayout::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK14QStackedLayout11minimumSizeEv(
    const QStackedLayout *self) {
  return new QSize(self->QStackedLayout::minimumSize());
}

//  QLayoutItem *QStackedLayout::itemAt(int a0) const
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_own_ZNK14QStackedLayout6itemAtEi(
    const QStackedLayout *self,
    int a0) {
  return self->QStackedLayout::itemAt(a0);
}

//  QLayoutItem *QStackedLayout::takeAt(int a0)
extern "C" Q_DECL_EXPORT
QLayoutItem *ritual_own_ZN14QStackedLayout6takeAtEi(
    QStackedLayout *self,
    int a0) {
  return self->QStackedLayout::takeAt(a0);
}

//  void QStackedLayout::setGeometry(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN14QStackedLayout11setGeometryERK5QRect(
    QStackedLayout *self,
    const QRect *rect) {
  self->QStackedLayout::setGeometry(*rect);
}

//  bool QStackedLayout::hasHeightForWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK14QStackedLayout17hasHeightForWidthEv(
    const QStackedLayout *self) {
  return self->QStackedLayout::hasHeightForWidth();
}

//  int QStackedLayout::heightForWidth(int width) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK14QStackedLayout14heightForWidthEi(
    const QStackedLayout *self,
    int width) {
  return self->QStackedLayout::heightForWidth(width);
}
