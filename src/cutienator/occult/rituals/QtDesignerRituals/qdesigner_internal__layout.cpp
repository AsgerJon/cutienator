//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/layout_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/layout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on qdesigner_internal::Layout may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct Ownqdesigner_internal_Layout : qdesigner_internal::Layout {
  using qdesigner_internal::Layout::finishLayout;
  using qdesigner_internal::Layout::prepareLayout;
};

//  A qdesigner_internal::Layout that Python can take functions over in. Every qdesigner_internal::Layout
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*Cuteqdesigner_internal_LayoutCall0)(const void *, int *);
typedef void (*Cuteqdesigner_internal_LayoutCall1)(const void *, int *);
typedef void (*Cuteqdesigner_internal_LayoutCall2)(const void *, int *);
typedef void (*Cuteqdesigner_internal_LayoutCall3)(const void *, int *);
typedef void (*Cuteqdesigner_internal_LayoutCall4)(const void *, int *);
typedef void (*Cuteqdesigner_internal_LayoutCall5)(const void *, bool, QLayout *, int *);
typedef bool (*Cuteqdesigner_internal_LayoutCall6)(const void *, bool *, bool *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_LayoutCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*Cuteqdesigner_internal_LayoutCall8)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_LayoutCall9)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_LayoutCall10)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_LayoutCall11)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_LayoutCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*Cuteqdesigner_internal_LayoutCall13)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class Cuteqdesigner_internal_Layout : public qdesigner_internal::Layout {
public:
  using qdesigner_internal::Layout::Layout;
  void *taken[14] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout4sortEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout8doLayoutEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout5setupEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout10undoLayoutEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout11breakLayoutEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout12finishLayoutEbP7QLayout")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN18qdesigner_internal6Layout13prepareLayoutERbS1_")) {
      taken[6] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[13] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void qdesigner_internal::Layout::sort()
  void sort() override {
    if (taken[0]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall0 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::Layout::doLayout()
  void doLayout() override {
    if (taken[1]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall1 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void qdesigner_internal::Layout::setup()
  void setup() override {
    if (taken[2]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall2 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Layout::setup();
  }

  //  void qdesigner_internal::Layout::undoLayout()
  void undoLayout() override {
    if (taken[3]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall3 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Layout::undoLayout();
  }

  //  void qdesigner_internal::Layout::breakLayout()
  void breakLayout() override {
    if (taken[4]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall4 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall4>(taken[4]);
      call(this, &handled);
      if (handled) return;
    }
    qdesigner_internal::Layout::breakLayout();
  }

  //  void qdesigner_internal::Layout::finishLayout(bool needMove, QLayout
  //      *layout)
  void finishLayout(bool needMove, QLayout *layout) override {
    if (taken[5]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall5 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall5>(taken[5]);
      call(this, needMove, layout, &handled);
      if (handled) return;
    }
    qdesigner_internal::Layout::finishLayout(needMove, layout);
  }

  //  bool qdesigner_internal::Layout::prepareLayout(bool &needMove, bool
  //      &needReparent)
  bool prepareLayout(bool &needMove, bool &needReparent) override {
    if (taken[6]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall6 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall6>(taken[6]);
      bool given = call(this, &needMove, &needReparent, &handled);
      if (handled) return given;
    }
    return qdesigner_internal::Layout::prepareLayout(needMove, needReparent);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[7]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall7 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall7>(taken[7]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[8]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall8 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall8>(taken[8]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[9]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall9 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall9>(taken[9]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[10]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall10 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall10>(taken[10]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[11]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall11 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall11>(taken[11]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall12 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall12>(taken[12]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[13]) {
      int handled = 0;
      Cuteqdesigner_internal_LayoutCall13 call = reinterpret_cast<Cuteqdesigner_internal_LayoutCall13>(taken[13]);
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
    return cuteClassMeta ? cuteClassMeta : qdesigner_internal::Layout::metaObject();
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
    return qdesigner_internal::Layout::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *qdesigner_internal::Layout::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal6Layout10metaObjectEv(
    const qdesigner_internal::Layout *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::Layout::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal6Layout11qt_metacastEPKc(
    qdesigner_internal::Layout *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::Layout::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal6Layout11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::Layout *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString qdesigner_internal::Layout::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN18qdesigner_internal6Layout2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(qdesigner_internal::Layout::tr(s, c, n));
}

//  qdesigner_internal::Layout::Layout(const QWidgetList &wl, QWidget *p,
//      QDesignerFormWindowInterface *fw, QWidget *lb, LayoutInfo::Type
//      layoutType)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Layout *ritual_ZN18qdesigner_internal6LayoutC1ERK5QListIP7QWidgetES3_P28QDesignerFormWindowInterfaceS3_NS_10LayoutInfo4TypeE(
    const QList<QWidget *> *wl,
    QWidget *p,
    QDesignerFormWindowInterface *fw,
    QWidget *lb,
    qdesigner_internal::LayoutInfo::Type layoutType) {
  return new Cuteqdesigner_internal_Layout(*wl, p, fw, lb, layoutType);
}

//  Layout *qdesigner_internal::Layout::createLayout(const QWidgetList
//      &widgets, QWidget *parentWidget, QDesignerFormWindowInterface *fw,
//      QWidget *layoutBase, LayoutInfo::Type layoutType)
extern "C" Q_DECL_EXPORT
qdesigner_internal::Layout *ritual_ZN18qdesigner_internal6Layout12createLayoutERK5QListIP7QWidgetES3_P28QDesignerFormWindowInterfaceS3_NS_10LayoutInfo4TypeE(
    const QList<QWidget *> *widgets,
    QWidget *parentWidget,
    QDesignerFormWindowInterface *fw,
    QWidget *layoutBase,
    qdesigner_internal::LayoutInfo::Type layoutType) {
  return qdesigner_internal::Layout::createLayout(
      *widgets,
      parentWidget,
      fw,
      layoutBase,
      layoutType);
}

//  qdesigner_internal::Layout::~Layout()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6LayoutD1Ev(
    qdesigner_internal::Layout *self) {
  delete self;
}

//  void qdesigner_internal::Layout::sort()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout4sortEv(
    qdesigner_internal::Layout *self) {
  self->sort();
}

//  void qdesigner_internal::Layout::doLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout8doLayoutEv(
    qdesigner_internal::Layout *self) {
  self->doLayout();
}

//  void qdesigner_internal::Layout::setup()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout5setupEv(
    qdesigner_internal::Layout *self) {
  self->setup();
}

//  void qdesigner_internal::Layout::undoLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout10undoLayoutEv(
    qdesigner_internal::Layout *self) {
  self->undoLayout();
}

//  void qdesigner_internal::Layout::breakLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout11breakLayoutEv(
    qdesigner_internal::Layout *self) {
  self->breakLayout();
}

//  const QWidgetList &qdesigner_internal::Layout::widgets() const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK18qdesigner_internal6Layout7widgetsEv(
    const qdesigner_internal::Layout *self) {
  return new QList<QWidget *>(self->widgets());
}

//  QWidget *qdesigner_internal::Layout::parentWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal6Layout12parentWidgetEv(
    const qdesigner_internal::Layout *self) {
  return self->parentWidget();
}

//  QWidget *qdesigner_internal::Layout::layoutBaseWidget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK18qdesigner_internal6Layout16layoutBaseWidgetEv(
    const qdesigner_internal::Layout *self) {
  return self->layoutBaseWidget();
}

//  bool qdesigner_internal::Layout::reparentLayoutWidget() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18qdesigner_internal6Layout20reparentLayoutWidgetEv(
    const qdesigner_internal::Layout *self) {
  return self->reparentLayoutWidget();
}

//  void qdesigner_internal::Layout::setReparentLayoutWidget(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout23setReparentLayoutWidgetEb(
    qdesigner_internal::Layout *self,
    bool v) {
  self->setReparentLayoutWidget(v);
}

//  void qdesigner_internal::Layout::finishLayout(bool needMove, QLayout
//      *layout)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout12finishLayoutEbP7QLayout(
    qdesigner_internal::Layout *self,
    bool needMove,
    QLayout *layout) {
  self->finishLayout(needMove, layout);
}

//  bool qdesigner_internal::Layout::prepareLayout(bool &needMove, bool
//      &needReparent)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internal6Layout13prepareLayoutERbS1_(
    qdesigner_internal::Layout *self,
    bool *needMove,
    bool *needReparent) {
  return self->prepareLayout(*needMove, *needReparent);
}

//  void qdesigner_internal::Layout::setWidgets(const QWidgetList &widgets)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout10setWidgetsERK5QListIP7QWidgetE(
    qdesigner_internal::Layout *self,
    const QList<QWidget *> *widgets) {
  self->setWidgets(*widgets);
}

//  QLayout *qdesigner_internal::Layout::createLayout(int type)
extern "C" Q_DECL_EXPORT
QLayout *ritual_ZN18qdesigner_internal6Layout12createLayoutEi(
    qdesigner_internal::Layout *self,
    int type) {
  return self->createLayout(type);
}

//  void qdesigner_internal::Layout::reparentToLayoutBase(QWidget *w)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout20reparentToLayoutBaseEP7QWidget(
    qdesigner_internal::Layout *self,
    QWidget *w) {
  self->reparentToLayoutBase(w);
}

//  void qdesigner_internal::Layout::widgetDestroyed()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal6Layout15widgetDestroyedEv(
    qdesigner_internal::Layout *self) {
  self->widgetDestroyed();
}

//  a Python function taken by a Cuteqdesigner_internal_Layout, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_qdesigner_internal_Layout(
    qdesigner_internal::Layout *self,
    const char *key,
    void *call) {
  return static_cast<Cuteqdesigner_internal_Layout *>(self)->take(key, call);
}

//  the method list moc wrote for qdesigner_internal::Layout, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_qdesigner_internal_Layout() {
  return &qdesigner_internal::Layout::staticMetaObject;
}

//  void qdesigner_internal::Layout::setup()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal6Layout5setupEv(
    qdesigner_internal::Layout *self) {
  self->qdesigner_internal::Layout::setup();
}

//  void qdesigner_internal::Layout::undoLayout()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal6Layout10undoLayoutEv(
    qdesigner_internal::Layout *self) {
  self->qdesigner_internal::Layout::undoLayout();
}

//  void qdesigner_internal::Layout::breakLayout()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal6Layout11breakLayoutEv(
    qdesigner_internal::Layout *self) {
  self->qdesigner_internal::Layout::breakLayout();
}

//  void qdesigner_internal::Layout::finishLayout(bool needMove, QLayout
//      *layout)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN18qdesigner_internal6Layout12finishLayoutEbP7QLayout(
    qdesigner_internal::Layout *self,
    bool needMove,
    QLayout *layout) {
  static_cast<Ownqdesigner_internal_Layout *>(self)->Ownqdesigner_internal_Layout::finishLayout(
      needMove,
      layout);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>

//  reads the data member QWidgetList qdesigner_internal::Layout::m_widgets
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_get_18qdesigner_internal6Layout9m_widgets(
    qdesigner_internal::Layout *self) {
  return &self->m_widgets;
}

//  writes the data member QWidgetList qdesigner_internal::Layout::m_widgets
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout9m_widgets(
    qdesigner_internal::Layout *self,
    const QList<QWidget *> *value) {
  self->m_widgets = *value;
}

//  reads the data member QWidget *
//      qdesigner_internal::Layout::m_parentWidget
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal6Layout14m_parentWidget(
    qdesigner_internal::Layout *self) {
  return self->m_parentWidget;
}

//  writes the data member QWidget *
//      qdesigner_internal::Layout::m_parentWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout14m_parentWidget(
    qdesigner_internal::Layout *self,
    QWidget *value) {
  self->m_parentWidget = value;
}

//  reads the data member QWidget * qdesigner_internal::Layout::m_layoutBase
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_18qdesigner_internal6Layout12m_layoutBase(
    qdesigner_internal::Layout *self) {
  return self->m_layoutBase;
}

//  writes the data member QWidget * qdesigner_internal::Layout::m_layoutBase
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout12m_layoutBase(
    qdesigner_internal::Layout *self,
    QWidget *value) {
  self->m_layoutBase = value;
}

//  reads the data member QDesignerFormWindowInterface *
//      qdesigner_internal::Layout::m_formWindow
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_get_18qdesigner_internal6Layout12m_formWindow(
    qdesigner_internal::Layout *self) {
  return self->m_formWindow;
}

//  writes the data member QDesignerFormWindowInterface *
//      qdesigner_internal::Layout::m_formWindow
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout12m_formWindow(
    qdesigner_internal::Layout *self,
    QDesignerFormWindowInterface *value) {
  self->m_formWindow = value;
}

//  reads the data member const LayoutInfo::Type
//      qdesigner_internal::Layout::m_layoutType
extern "C" Q_DECL_EXPORT
qdesigner_internal::LayoutInfo::Type ritual_get_18qdesigner_internal6Layout12m_layoutType(
    qdesigner_internal::Layout *self) {
  return self->m_layoutType;
}

//  reads the data member QPoint qdesigner_internal::Layout::m_startPoint
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18qdesigner_internal6Layout12m_startPoint(
    qdesigner_internal::Layout *self) {
  return &self->m_startPoint;
}

//  writes the data member QPoint qdesigner_internal::Layout::m_startPoint
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout12m_startPoint(
    qdesigner_internal::Layout *self,
    const QPoint *value) {
  self->m_startPoint = *value;
}

//  reads the data member QRect qdesigner_internal::Layout::m_oldGeometry
extern "C" Q_DECL_EXPORT
QRect *ritual_get_18qdesigner_internal6Layout13m_oldGeometry(
    qdesigner_internal::Layout *self) {
  return &self->m_oldGeometry;
}

//  writes the data member QRect qdesigner_internal::Layout::m_oldGeometry
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout13m_oldGeometry(
    qdesigner_internal::Layout *self,
    const QRect *value) {
  self->m_oldGeometry = *value;
}

//  reads the data member bool
//      qdesigner_internal::Layout::m_reparentLayoutWidget
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal6Layout22m_reparentLayoutWidget(
    qdesigner_internal::Layout *self) {
  return self->m_reparentLayoutWidget;
}

//  writes the data member bool
//      qdesigner_internal::Layout::m_reparentLayoutWidget
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout22m_reparentLayoutWidget(
    qdesigner_internal::Layout *self,
    bool value) {
  self->m_reparentLayoutWidget = value;
}

//  reads the data member const bool qdesigner_internal::Layout::m_isBreak
extern "C" Q_DECL_EXPORT
bool ritual_get_18qdesigner_internal6Layout9m_isBreak(
    qdesigner_internal::Layout *self) {
  return self->m_isBreak;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool qdesigner_internal::Layout::prepareLayout(bool &needMove, bool
//      &needReparent)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN18qdesigner_internal6Layout13prepareLayoutERbS1_(
    qdesigner_internal::Layout *self,
    bool *needMove,
    bool *needReparent) {
  return static_cast<Ownqdesigner_internal_Layout *>(self)->Ownqdesigner_internal_Layout::prepareLayout(
      *needMove,
      *needReparent);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QWidget *, QRect>
//      qdesigner_internal::Layout::m_geometries
extern "C" Q_DECL_EXPORT
QHash<QWidget *, QRect> *ritual_get_18qdesigner_internal6Layout12m_geometries(
    qdesigner_internal::Layout *self) {
  return &self->m_geometries;
}

//  writes the data member QHash<QWidget *, QRect>
//      qdesigner_internal::Layout::m_geometries
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal6Layout12m_geometries(
    qdesigner_internal::Layout *self,
    const QHash<QWidget *, QRect> *value) {
  self->m_geometries = *value;
}
