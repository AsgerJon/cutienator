//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qgraphicslayout.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/qgraphicslayout.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <cstring>

//  A QGraphicsLayout that Python can take functions over in. Every QGraphicsLayout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall0)(const void *, qreal *, qreal *, qreal *, qreal *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall1)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall2)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef int (*CuteQGraphicsLayoutCall4)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void * (*CuteQGraphicsLayoutCall5)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall6)(const void *, int, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef void (*CuteQGraphicsLayoutCall7)(const void *, const QRectF *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef bool (*CuteQGraphicsLayoutCall8)(const void *, int *);
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
typedef const QSizeF * (*CuteQGraphicsLayoutCall9)(const void *, int, const QSizeF *, int *);
#endif  // QT_CONFIG(graphicsview)
class CuteQGraphicsLayout : public QGraphicsLayout {
public:
  using QGraphicsLayout::QGraphicsLayout;
  void *taken[10] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem18getContentsMarginsEPdS0_S0_S0_")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout10invalidateEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem14updateGeometryEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout11widgetEventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout5countEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK15QGraphicsLayout6itemAtEi")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN15QGraphicsLayout8removeAtEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZN19QGraphicsLayoutItem11setGeometryERK6QRectF")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem7isEmptyEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
    if (!std::strcmp(key, "_ZNK19QGraphicsLayoutItem8sizeHintEN2Qt8SizeHintERK6QSizeF")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top,
  //      qreal *right, qreal *bottom) const
  void getContentsMargins(
      qreal *left,
      qreal *top,
      qreal *right,
      qreal *bottom) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall0 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall0>(taken[0]);
      cuteCall(this, left, top, right, bottom, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::getContentsMargins(left, top, right, bottom);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::invalidate()
  void invalidate() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall1 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::invalidate();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::updateGeometry()
  void updateGeometry() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall2 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::updateGeometry();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::widgetEvent(QEvent *e)
  void widgetEvent(QEvent *e) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall3 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall3>(taken[3]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayout::widgetEvent(e);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  int QGraphicsLayout::count() const
  int count() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall4 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QGraphicsLayoutItem *QGraphicsLayout::itemAt(int i) const
  QGraphicsLayoutItem *itemAt(int i) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall5 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall5>(taken[5]);
      void * cuteGiven = cuteCall(this, i, &cuteHandled);
      if (cuteHandled) return static_cast<QGraphicsLayoutItem *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayout::removeAt(int index)
  void removeAt(int index) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall6 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall6>(taken[6]);
      cuteCall(this, index, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  void QGraphicsLayoutItem::setGeometry(const QRectF &rect)
  void setGeometry(const QRectF &rect) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall7 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall7>(taken[7]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
    QGraphicsLayoutItem::setGeometry(rect);
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  bool QGraphicsLayoutItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall8 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QGraphicsLayoutItem::isEmpty();
  }
#endif  // QT_CONFIG(graphicsview)

#if QT_CONFIG(graphicsview)
  //  QSizeF QGraphicsLayoutItem::sizeHint(Qt::SizeHint which, const QSizeF
  //      &constraint) const
  QSizeF sizeHint(
      Qt::SizeHint which,
      const QSizeF &constraint) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQGraphicsLayoutCall9 cuteCall = reinterpret_cast<CuteQGraphicsLayoutCall9>(taken[9]);
      const QSizeF * cuteGiven = cuteCall(this, static_cast<int>(which), &constraint, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSizeF();
  }
#endif  // QT_CONFIG(graphicsview)
};

//  QGraphicsLayout::QGraphicsLayout(QGraphicsLayoutItem *parent)
extern "C" Q_DECL_EXPORT
QGraphicsLayout *ritual_ZN15QGraphicsLayoutC1EP19QGraphicsLayoutItem(
    QGraphicsLayoutItem *parent) {
  return new CuteQGraphicsLayout(parent);
}

//  QGraphicsLayout::~QGraphicsLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayoutD1Ev(QGraphicsLayout *self) {
  delete self;
}

//  void QGraphicsLayout::setContentsMargins(qreal left, qreal top, qreal
//      right, qreal bottom)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout18setContentsMarginsEdddd(
    QGraphicsLayout *self,
    qreal left,
    qreal top,
    qreal right,
    qreal bottom) {
  self->setContentsMargins(left, top, right, bottom);
}

//  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top, qreal
//      *right, qreal *bottom) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QGraphicsLayout18getContentsMarginsEPdS0_S0_S0_(
    const QGraphicsLayout *self,
    qreal *left,
    qreal *top,
    qreal *right,
    qreal *bottom) {
  self->getContentsMargins(left, top, right, bottom);
}

//  void QGraphicsLayout::activate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout8activateEv(QGraphicsLayout *self) {
  self->activate();
}

//  bool QGraphicsLayout::isActivated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGraphicsLayout11isActivatedEv(
    const QGraphicsLayout *self) {
  return self->isActivated();
}

//  void QGraphicsLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout10invalidateEv(QGraphicsLayout *self) {
  self->invalidate();
}

//  void QGraphicsLayout::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout14updateGeometryEv(QGraphicsLayout *self) {
  self->updateGeometry();
}

//  void QGraphicsLayout::widgetEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout11widgetEventEP6QEvent(
    QGraphicsLayout *self,
    QEvent *e) {
  self->widgetEvent(e);
}

//  int QGraphicsLayout::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QGraphicsLayout5countEv(const QGraphicsLayout *self) {
  return self->count();
}

//  QGraphicsLayoutItem *QGraphicsLayout::itemAt(int i) const
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_ZNK15QGraphicsLayout6itemAtEi(
    const QGraphicsLayout *self,
    int i) {
  return self->itemAt(i);
}

//  void QGraphicsLayout::removeAt(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout8removeAtEi(
    QGraphicsLayout *self,
    int index) {
  self->removeAt(index);
}

//  void QGraphicsLayout::setInstantInvalidatePropagation(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout31setInstantInvalidatePropagationEb(
    bool enable) {
  QGraphicsLayout::setInstantInvalidatePropagation(enable);
}

//  bool QGraphicsLayout::instantInvalidatePropagation()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGraphicsLayout28instantInvalidatePropagationEv() {
  return QGraphicsLayout::instantInvalidatePropagation();
}

//  QGraphicsLayout::QGraphicsLayout(QGraphicsLayoutPrivate &a0,
//      QGraphicsLayoutItem *a1)
extern "C" Q_DECL_EXPORT
QGraphicsLayout *ritual_ZN15QGraphicsLayoutC1ER22QGraphicsLayoutPrivateP19QGraphicsLayoutItem(
    QGraphicsLayoutPrivate *a0,
    QGraphicsLayoutItem *a1) {
  return new CuteQGraphicsLayout(*a0, a1);
}

//  void QGraphicsLayout::addChildLayoutItem(QGraphicsLayoutItem *layoutItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGraphicsLayout18addChildLayoutItemEP19QGraphicsLayoutItem(
    QGraphicsLayout *self,
    QGraphicsLayoutItem *layoutItem) {
  self->addChildLayoutItem(layoutItem);
}

//  QGraphicsLayoutPrivate *QGraphicsLayout::d_func()
extern "C" Q_DECL_EXPORT
QGraphicsLayoutPrivate *ritual_ZN15QGraphicsLayout6d_funcEv(
    QGraphicsLayout *self) {
  return self->d_func();
}

//  const QGraphicsLayoutPrivate *QGraphicsLayout::d_func() const
extern "C" Q_DECL_EXPORT
const QGraphicsLayoutPrivate *ritual_ZNK15QGraphicsLayout6d_funcEv(
    const QGraphicsLayout *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQGraphicsLayout, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGraphicsLayout(
    QGraphicsLayout *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGraphicsLayout *>(self)->take(key, call);
}

//  void QGraphicsLayout::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsLayout10invalidateEv(QGraphicsLayout *self) {
  self->QGraphicsLayout::invalidate();
}

//  void QGraphicsLayout::updateGeometry()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsLayout14updateGeometryEv(
    QGraphicsLayout *self) {
  self->QGraphicsLayout::updateGeometry();
}

//  void QGraphicsLayout::widgetEvent(QEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QGraphicsLayout11widgetEventEP6QEvent(
    QGraphicsLayout *self,
    QEvent *e) {
  self->QGraphicsLayout::widgetEvent(e);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  void QGraphicsLayout::getContentsMargins(qreal *left, qreal *top, qreal
//      *right, qreal *bottom) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QGraphicsLayout18getContentsMarginsEPdS0_S0_S0_(
    const QGraphicsLayout *self,
    qreal *left,
    qreal *top,
    qreal *right,
    qreal *bottom) {
  self->QGraphicsLayout::getContentsMargins(left, top, right, bottom);
}

//  the QMetaType of QGraphicsLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsLayout() {
  return new QMetaType(QMetaType::fromType<QGraphicsLayout>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
