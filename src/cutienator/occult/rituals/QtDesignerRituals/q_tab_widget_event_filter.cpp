//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_tabwidget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_tabwidget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QTabWidgetEventFilter that Python can take functions over in. Every QTabWidgetEventFilter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTabWidgetEventFilterCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQTabWidgetEventFilterCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTabWidgetEventFilterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTabWidgetEventFilterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTabWidgetEventFilterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTabWidgetEventFilterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTabWidgetEventFilterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTabWidgetEventFilter : public QTabWidgetEventFilter {
public:
  using QTabWidgetEventFilter::QTabWidgetEventFilter;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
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
  //  bool QTabWidgetEventFilter::eventFilter(QObject *o, QEvent *e)
  bool eventFilter(QObject *o, QEvent *e) override {
    if (taken[0]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall0 call = reinterpret_cast<CuteQTabWidgetEventFilterCall0>(taken[0]);
      bool given = call(this, o, e, &handled);
      if (handled) return given;
    }
    return QTabWidgetEventFilter::eventFilter(o, e);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall1 call = reinterpret_cast<CuteQTabWidgetEventFilterCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall2 call = reinterpret_cast<CuteQTabWidgetEventFilterCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall3 call = reinterpret_cast<CuteQTabWidgetEventFilterCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall4 call = reinterpret_cast<CuteQTabWidgetEventFilterCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall5 call = reinterpret_cast<CuteQTabWidgetEventFilterCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQTabWidgetEventFilterCall6 call = reinterpret_cast<CuteQTabWidgetEventFilterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QTabWidgetEventFilter::metaObject();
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
    return QTabWidgetEventFilter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTabWidgetEventFilter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK21QTabWidgetEventFilter10metaObjectEv(
    const QTabWidgetEventFilter *self) {
  return self->metaObject();
}

//  void *QTabWidgetEventFilter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN21QTabWidgetEventFilter11qt_metacastEPKc(
    QTabWidgetEventFilter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTabWidgetEventFilter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QTabWidgetEventFilter11qt_metacallEN11QMetaObject4CallEiPPv(
    QTabWidgetEventFilter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTabWidgetEventFilter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN21QTabWidgetEventFilter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTabWidgetEventFilter::tr(s, c, n));
}

//  QTabWidgetEventFilter::QTabWidgetEventFilter(QTabWidget *parent)
extern "C" Q_DECL_EXPORT
QTabWidgetEventFilter *ritual_ZN21QTabWidgetEventFilterC1EP10QTabWidget(
    QTabWidget *parent) {
  return new CuteQTabWidgetEventFilter(parent);
}

//  QTabWidgetEventFilter::~QTabWidgetEventFilter()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTabWidgetEventFilterD1Ev(QTabWidgetEventFilter *self) {
  delete self;
}

//  void QTabWidgetEventFilter::install(QTabWidget *tabWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTabWidgetEventFilter7installEP10QTabWidget(
    QTabWidget *tabWidget) {
  QTabWidgetEventFilter::install(tabWidget);
}

//  QTabWidgetEventFilter *QTabWidgetEventFilter::eventFilterOf(const
//      QTabWidget *tabWidget)
extern "C" Q_DECL_EXPORT
QTabWidgetEventFilter *ritual_ZN21QTabWidgetEventFilter13eventFilterOfEPK10QTabWidget(
    const QTabWidget *tabWidget) {
  return QTabWidgetEventFilter::eventFilterOf(tabWidget);
}

//  QMenu *QTabWidgetEventFilter::addTabWidgetContextMenuActions(const
//      QTabWidget *tabWidget, QMenu *popup)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN21QTabWidgetEventFilter30addTabWidgetContextMenuActionsEPK10QTabWidgetP5QMenu(
    const QTabWidget *tabWidget,
    QMenu *popup) {
  return QTabWidgetEventFilter::addTabWidgetContextMenuActions(
      tabWidget,
      popup);
}

//  QMenu *QTabWidgetEventFilter::addContextMenuActions(QMenu *popup)
extern "C" Q_DECL_EXPORT
QMenu *ritual_ZN21QTabWidgetEventFilter21addContextMenuActionsEP5QMenu(
    QTabWidgetEventFilter *self,
    QMenu *popup) {
  return self->addContextMenuActions(popup);
}

//  bool QTabWidgetEventFilter::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QTabWidgetEventFilter11eventFilterEP7QObjectP6QEvent(
    QTabWidgetEventFilter *self,
    QObject *o,
    QEvent *e) {
  return self->eventFilter(o, e);
}

//  QDesignerFormWindowInterface *QTabWidgetEventFilter::formWindow() const
extern "C" Q_DECL_EXPORT
QDesignerFormWindowInterface *ritual_ZNK21QTabWidgetEventFilter10formWindowEv(
    const QTabWidgetEventFilter *self) {
  return self->formWindow();
}

//  void QTabWidgetEventFilter::removeCurrentPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTabWidgetEventFilter17removeCurrentPageEv(
    QTabWidgetEventFilter *self) {
  self->removeCurrentPage();
}

//  void QTabWidgetEventFilter::addPage()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTabWidgetEventFilter7addPageEv(
    QTabWidgetEventFilter *self) {
  self->addPage();
}

//  void QTabWidgetEventFilter::addPageAfter()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QTabWidgetEventFilter12addPageAfterEv(
    QTabWidgetEventFilter *self) {
  self->addPageAfter();
}

//  int QTabWidgetEventFilter::pageFromPosition(const QPoint &pos, QRect
//      &rect) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QTabWidgetEventFilter16pageFromPositionERK6QPointR5QRect(
    const QTabWidgetEventFilter *self,
    const QPoint *pos,
    QRect *rect) {
  return self->pageFromPosition(*pos, *rect);
}

//  QTabBar *QTabWidgetEventFilter::tabBar() const
extern "C" Q_DECL_EXPORT
QTabBar *ritual_ZNK21QTabWidgetEventFilter6tabBarEv(
    const QTabWidgetEventFilter *self) {
  return self->tabBar();
}

//  a Python function taken by a CuteQTabWidgetEventFilter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTabWidgetEventFilter(
    QTabWidgetEventFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTabWidgetEventFilter *>(self)->take(key, call);
}

//  the method list moc wrote for QTabWidgetEventFilter, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTabWidgetEventFilter() {
  return &QTabWidgetEventFilter::staticMetaObject;
}

//  bool QTabWidgetEventFilter::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QTabWidgetEventFilter11eventFilterEP7QObjectP6QEvent(
    QTabWidgetEventFilter *self,
    QObject *o,
    QEvent *e) {
  return self->QTabWidgetEventFilter::eventFilter(o, e);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qicon.h>

//  reads the data member QTabWidget * QTabWidgetEventFilter::m_tabWidget
extern "C" Q_DECL_EXPORT
QTabWidget *ritual_get_21QTabWidgetEventFilter11m_tabWidget(
    QTabWidgetEventFilter *self) {
  return self->m_tabWidget;
}

//  writes the data member QTabWidget * QTabWidgetEventFilter::m_tabWidget
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter11m_tabWidget(
    QTabWidgetEventFilter *self,
    QTabWidget *value) {
  self->m_tabWidget = value;
}

//  reads the data member QPoint QTabWidgetEventFilter::m_pressPoint
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_21QTabWidgetEventFilter12m_pressPoint(
    QTabWidgetEventFilter *self) {
  return &self->m_pressPoint;
}

//  writes the data member QPoint QTabWidgetEventFilter::m_pressPoint
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter12m_pressPoint(
    QTabWidgetEventFilter *self,
    const QPoint *value) {
  self->m_pressPoint = *value;
}

//  reads the data member QWidget * QTabWidgetEventFilter::m_dropIndicator
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_21QTabWidgetEventFilter15m_dropIndicator(
    QTabWidgetEventFilter *self) {
  return self->m_dropIndicator;
}

//  writes the data member QWidget * QTabWidgetEventFilter::m_dropIndicator
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter15m_dropIndicator(
    QTabWidgetEventFilter *self,
    QWidget *value) {
  self->m_dropIndicator = value;
}

//  reads the data member int QTabWidgetEventFilter::m_dragIndex
extern "C" Q_DECL_EXPORT
int ritual_get_21QTabWidgetEventFilter11m_dragIndex(
    QTabWidgetEventFilter *self) {
  return self->m_dragIndex;
}

//  writes the data member int QTabWidgetEventFilter::m_dragIndex
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter11m_dragIndex(
    QTabWidgetEventFilter *self,
    int value) {
  self->m_dragIndex = value;
}

//  reads the data member QWidget * QTabWidgetEventFilter::m_dragPage
extern "C" Q_DECL_EXPORT
QWidget *ritual_get_21QTabWidgetEventFilter10m_dragPage(
    QTabWidgetEventFilter *self) {
  return self->m_dragPage;
}

//  writes the data member QWidget * QTabWidgetEventFilter::m_dragPage
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter10m_dragPage(
    QTabWidgetEventFilter *self,
    QWidget *value) {
  self->m_dragPage = value;
}

//  reads the data member QString QTabWidgetEventFilter::m_dragLabel
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QTabWidgetEventFilter11m_dragLabel(
    QTabWidgetEventFilter *self) {
  return new QString(self->m_dragLabel);
}

//  writes the data member QString QTabWidgetEventFilter::m_dragLabel
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter11m_dragLabel(
    QTabWidgetEventFilter *self,
    const QString *value) {
  self->m_dragLabel = *value;
}

//  reads the data member QIcon QTabWidgetEventFilter::m_dragIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_21QTabWidgetEventFilter10m_dragIcon(
    QTabWidgetEventFilter *self) {
  return &self->m_dragIcon;
}

//  writes the data member QIcon QTabWidgetEventFilter::m_dragIcon
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter10m_dragIcon(
    QTabWidgetEventFilter *self,
    const QIcon *value) {
  self->m_dragIcon = *value;
}

//  reads the data member bool QTabWidgetEventFilter::m_mousePressed
extern "C" Q_DECL_EXPORT
bool ritual_get_21QTabWidgetEventFilter14m_mousePressed(
    QTabWidgetEventFilter *self) {
  return self->m_mousePressed;
}

//  writes the data member bool QTabWidgetEventFilter::m_mousePressed
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter14m_mousePressed(
    QTabWidgetEventFilter *self,
    bool value) {
  self->m_mousePressed = value;
}

//  reads the data member QAction * QTabWidgetEventFilter::m_actionDeletePage
extern "C" Q_DECL_EXPORT
QAction *ritual_get_21QTabWidgetEventFilter18m_actionDeletePage(
    QTabWidgetEventFilter *self) {
  return self->m_actionDeletePage;
}

//  writes the data member QAction *
//      QTabWidgetEventFilter::m_actionDeletePage
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter18m_actionDeletePage(
    QTabWidgetEventFilter *self,
    QAction *value) {
  self->m_actionDeletePage = value;
}

//  reads the data member QAction * QTabWidgetEventFilter::m_actionInsertPage
extern "C" Q_DECL_EXPORT
QAction *ritual_get_21QTabWidgetEventFilter18m_actionInsertPage(
    QTabWidgetEventFilter *self) {
  return self->m_actionInsertPage;
}

//  writes the data member QAction *
//      QTabWidgetEventFilter::m_actionInsertPage
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter18m_actionInsertPage(
    QTabWidgetEventFilter *self,
    QAction *value) {
  self->m_actionInsertPage = value;
}

//  reads the data member QAction *
//      QTabWidgetEventFilter::m_actionInsertPageAfter
extern "C" Q_DECL_EXPORT
QAction *ritual_get_21QTabWidgetEventFilter23m_actionInsertPageAfter(
    QTabWidgetEventFilter *self) {
  return self->m_actionInsertPageAfter;
}

//  writes the data member QAction *
//      QTabWidgetEventFilter::m_actionInsertPageAfter
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter23m_actionInsertPageAfter(
    QTabWidgetEventFilter *self,
    QAction *value) {
  self->m_actionInsertPageAfter = value;
}

//  reads the data member qdesigner_internal::PromotionTaskMenu *
//      QTabWidgetEventFilter::m_pagePromotionTaskMenu
extern "C" Q_DECL_EXPORT
qdesigner_internal::PromotionTaskMenu *ritual_get_21QTabWidgetEventFilter23m_pagePromotionTaskMenu(
    QTabWidgetEventFilter *self) {
  return self->m_pagePromotionTaskMenu;
}

//  writes the data member qdesigner_internal::PromotionTaskMenu *
//      QTabWidgetEventFilter::m_pagePromotionTaskMenu
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter23m_pagePromotionTaskMenu(
    QTabWidgetEventFilter *self,
    qdesigner_internal::PromotionTaskMenu *value) {
  self->m_pagePromotionTaskMenu = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QTabBar>
//      QTabWidgetEventFilter::m_cachedTabBar
extern "C" Q_DECL_EXPORT
QTabBar *ritual_get_21QTabWidgetEventFilter14m_cachedTabBar(
    QTabWidgetEventFilter *self) {
  return (self->m_cachedTabBar).data();
}

//  writes the data member QPointer<QTabBar>
//      QTabWidgetEventFilter::m_cachedTabBar
extern "C" Q_DECL_EXPORT
void ritual_set_21QTabWidgetEventFilter14m_cachedTabBar(
    QTabWidgetEventFilter *self,
    QTabBar *value) {
  self->m_cachedTabBar = QPointer<QTabBar>(value);
}
