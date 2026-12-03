//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qcompleter.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(completer)
#if QT_CONFIG(completer)
#include <QtWidgets/qcompleter.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qrect.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QCompleter may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQCompleter : QCompleter {
  using QCompleter::eventFilter;
  using QCompleter::event;
};

//  A QCompleter that Python can take functions over in. Every QCompleter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(completer)
typedef QString * (*CuteQCompleterCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(completer)
#if QT_CONFIG(completer)
typedef const QList<QString> * (*CuteQCompleterCall1)(const void *, const QString *, int *);
#endif  // QT_CONFIG(completer)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
typedef bool (*CuteQCompleterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
typedef bool (*CuteQCompleterCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCompleterCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCompleterCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCompleterCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCompleterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQCompleterCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQCompleter : public QCompleter {
public:
  using QCompleter::QCompleter;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(completer)
    if (!std::strcmp(key, "_ZNK10QCompleter13pathFromIndexERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(completer)
#if QT_CONFIG(completer)
    if (!std::strcmp(key, "_ZNK10QCompleter9splitPathERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(completer)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(completer)
  //  QString QCompleter::pathFromIndex(const QModelIndex &index) const
  QString pathFromIndex(const QModelIndex &index) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCompleterCall0 cuteCall = reinterpret_cast<CuteQCompleterCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QCompleter::pathFromIndex(index);
  }
#endif  // QT_CONFIG(completer)

#if QT_CONFIG(completer)
  //  QStringList QCompleter::splitPath(const QString &path) const
  QStringList splitPath(const QString &path) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCompleterCall1 cuteCall = reinterpret_cast<CuteQCompleterCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &path, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QCompleter::splitPath(path);
  }
#endif  // QT_CONFIG(completer)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
  //  bool QCompleter::eventFilter(QObject *o, QEvent *e)
  bool eventFilter(QObject *o, QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQCompleterCall2 cuteCall = reinterpret_cast<CuteQCompleterCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, o, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCompleter::eventFilter(o, e);
  }
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
  //  bool QCompleter::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQCompleterCall3 cuteCall = reinterpret_cast<CuteQCompleterCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QCompleter::event(a0);
  }
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQCompleterCall4 cuteCall = reinterpret_cast<CuteQCompleterCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQCompleterCall5 cuteCall = reinterpret_cast<CuteQCompleterCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQCompleterCall6 cuteCall = reinterpret_cast<CuteQCompleterCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQCompleterCall7 cuteCall = reinterpret_cast<CuteQCompleterCall7>(taken[7]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQCompleterCall8 cuteCall = reinterpret_cast<CuteQCompleterCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QCompleter::metaObject();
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
    return QCompleter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QCompleter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QCompleter10metaObjectEv(
    const QCompleter *self) {
  return self->metaObject();
}

//  void *QCompleter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QCompleter11qt_metacastEPKc(
    QCompleter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QCompleter::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QCompleter11qt_metacallEN11QMetaObject4CallEiPPv(
    QCompleter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QCompleter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QCompleter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QCompleter::tr(s, c, n));
}

//  QCompleter::QCompleter(QObject *parent)
extern "C" Q_DECL_EXPORT
QCompleter *ritual_ZN10QCompleterC1EP7QObject(QObject *parent) {
  return new CuteQCompleter(parent);
}

//  QCompleter::QCompleter(QAbstractItemModel *model, QObject *parent)
extern "C" Q_DECL_EXPORT
QCompleter *ritual_ZN10QCompleterC1EP18QAbstractItemModelP7QObject(
    QAbstractItemModel *model,
    QObject *parent) {
  return new CuteQCompleter(model, parent);
}

#if QT_CONFIG(stringlistmodel)
//  QCompleter::QCompleter(const QStringList &completions, QObject *parent)
extern "C" Q_DECL_EXPORT
QCompleter *ritual_ZN10QCompleterC1ERK5QListI7QStringEP7QObject(
    const QList<QString> *completions,
    QObject *parent) {
  return new CuteQCompleter(*completions, parent);
}
#endif  // QT_CONFIG(stringlistmodel)

//  QCompleter::~QCompleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleterD1Ev(QCompleter *self) {
  delete self;
}

//  void QCompleter::setWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter9setWidgetEP7QWidget(
    QCompleter *self,
    QWidget *widget) {
  self->setWidget(widget);
}

//  QWidget *QCompleter::widget() const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK10QCompleter6widgetEv(const QCompleter *self) {
  return self->widget();
}

//  void QCompleter::setModel(QAbstractItemModel *c)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter8setModelEP18QAbstractItemModel(
    QCompleter *self,
    QAbstractItemModel *c) {
  self->setModel(c);
}

//  QAbstractItemModel *QCompleter::model() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK10QCompleter5modelEv(const QCompleter *self) {
  return self->model();
}

//  void QCompleter::setCompletionMode(CompletionMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter17setCompletionModeENS_14CompletionModeE(
    QCompleter *self,
    QCompleter::CompletionMode mode) {
  self->setCompletionMode(mode);
}

//  CompletionMode QCompleter::completionMode() const
extern "C" Q_DECL_EXPORT
QCompleter::CompletionMode ritual_ZNK10QCompleter14completionModeEv(
    const QCompleter *self) {
  return self->completionMode();
}

//  void QCompleter::setFilterMode(Qt::MatchFlags filterMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter13setFilterModeE6QFlagsIN2Qt9MatchFlagEE(
    QCompleter *self,
    int filterMode) {
  self->setFilterMode(QFlags<Qt::MatchFlag>::fromInt(filterMode));
}

//  Qt::MatchFlags QCompleter::filterMode() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter10filterModeEv(const QCompleter *self) {
  return static_cast<int>(self->filterMode().toInt());
}

//  QAbstractItemView *QCompleter::popup() const
extern "C" Q_DECL_EXPORT
QAbstractItemView *ritual_ZNK10QCompleter5popupEv(const QCompleter *self) {
  return self->popup();
}

//  void QCompleter::setPopup(QAbstractItemView *popup)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter8setPopupEP17QAbstractItemView(
    QCompleter *self,
    QAbstractItemView *popup) {
  self->setPopup(popup);
}

//  void QCompleter::setCaseSensitivity(Qt::CaseSensitivity caseSensitivity)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter18setCaseSensitivityEN2Qt15CaseSensitivityE(
    QCompleter *self,
    Qt::CaseSensitivity caseSensitivity) {
  self->setCaseSensitivity(caseSensitivity);
}

//  Qt::CaseSensitivity QCompleter::caseSensitivity() const
extern "C" Q_DECL_EXPORT
Qt::CaseSensitivity ritual_ZNK10QCompleter15caseSensitivityEv(
    const QCompleter *self) {
  return self->caseSensitivity();
}

//  void QCompleter::setModelSorting(ModelSorting sorting)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter15setModelSortingENS_12ModelSortingE(
    QCompleter *self,
    QCompleter::ModelSorting sorting) {
  self->setModelSorting(sorting);
}

//  ModelSorting QCompleter::modelSorting() const
extern "C" Q_DECL_EXPORT
QCompleter::ModelSorting ritual_ZNK10QCompleter12modelSortingEv(
    const QCompleter *self) {
  return self->modelSorting();
}

//  void QCompleter::setCompletionColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter19setCompletionColumnEi(
    QCompleter *self,
    int column) {
  self->setCompletionColumn(column);
}

//  int QCompleter::completionColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter16completionColumnEv(const QCompleter *self) {
  return self->completionColumn();
}

//  void QCompleter::setCompletionRole(int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter17setCompletionRoleEi(QCompleter *self, int role) {
  self->setCompletionRole(role);
}

//  int QCompleter::completionRole() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter14completionRoleEv(const QCompleter *self) {
  return self->completionRole();
}

//  bool QCompleter::wrapAround() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QCompleter10wrapAroundEv(const QCompleter *self) {
  return self->wrapAround();
}

//  int QCompleter::maxVisibleItems() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter15maxVisibleItemsEv(const QCompleter *self) {
  return self->maxVisibleItems();
}

//  void QCompleter::setMaxVisibleItems(int maxItems)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter18setMaxVisibleItemsEi(
    QCompleter *self,
    int maxItems) {
  self->setMaxVisibleItems(maxItems);
}

//  int QCompleter::completionCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter15completionCountEv(const QCompleter *self) {
  return self->completionCount();
}

//  bool QCompleter::setCurrentRow(int row)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QCompleter13setCurrentRowEi(QCompleter *self, int row) {
  return self->setCurrentRow(row);
}

//  int QCompleter::currentRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QCompleter10currentRowEv(const QCompleter *self) {
  return self->currentRow();
}

//  QModelIndex QCompleter::currentIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QCompleter12currentIndexEv(const QCompleter *self) {
  return new QModelIndex(self->currentIndex());
}

//  QString QCompleter::currentCompletion() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QCompleter17currentCompletionEv(
    const QCompleter *self) {
  return new QString(self->currentCompletion());
}

//  QAbstractItemModel *QCompleter::completionModel() const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK10QCompleter15completionModelEv(
    const QCompleter *self) {
  return self->completionModel();
}

//  QString QCompleter::completionPrefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QCompleter16completionPrefixEv(const QCompleter *self) {
  return new QString(self->completionPrefix());
}

//  void QCompleter::setCompletionPrefix(const QString &prefix)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter19setCompletionPrefixERK7QString(
    QCompleter *self,
    const QString *prefix) {
  self->setCompletionPrefix(*prefix);
}

//  void QCompleter::complete(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter8completeERK5QRect(
    QCompleter *self,
    const QRect *rect) {
  self->complete(*rect);
}

//  void QCompleter::setWrapAround(bool wrap)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter13setWrapAroundEb(QCompleter *self, bool wrap) {
  self->setWrapAround(wrap);
}

//  QString QCompleter::pathFromIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QCompleter13pathFromIndexERK11QModelIndex(
    const QCompleter *self,
    const QModelIndex *index) {
  return new QString(self->pathFromIndex(*index));
}

//  QStringList QCompleter::splitPath(const QString &path) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK10QCompleter9splitPathERK7QString(
    const QCompleter *self,
    const QString *path) {
  return new QList<QString>(self->splitPath(*path));
}

//  bool QCompleter::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QCompleter11eventFilterEP7QObjectP6QEvent(
    QCompleter *self,
    QObject *o,
    QEvent *e) {
  return self->eventFilter(o, e);
}

//  bool QCompleter::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QCompleter5eventEP6QEvent(QCompleter *self, QEvent *a0) {
  return self->event(a0);
}

//  void QCompleter::activated(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter9activatedERK7QString(
    QCompleter *self,
    const QString *text) {
  self->activated(*text);
}

//  void QCompleter::activated(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter9activatedERK11QModelIndex(
    QCompleter *self,
    const QModelIndex *index) {
  self->activated(*index);
}

//  void QCompleter::highlighted(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter11highlightedERK7QString(
    QCompleter *self,
    const QString *text) {
  self->highlighted(*text);
}

//  void QCompleter::highlighted(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QCompleter11highlightedERK11QModelIndex(
    QCompleter *self,
    const QModelIndex *index) {
  self->highlighted(*index);
}

//  QCompleterPrivate *QCompleter::d_func()
extern "C" Q_DECL_EXPORT
QCompleterPrivate *ritual_ZN10QCompleter6d_funcEv(QCompleter *self) {
  return self->d_func();
}

//  const QCompleterPrivate *QCompleter::d_func() const
extern "C" Q_DECL_EXPORT
const QCompleterPrivate *ritual_ZNK10QCompleter6d_funcEv(
    const QCompleter *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQCompleter, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QCompleter(QCompleter *self, const char *key, void *call) {
  return static_cast<CuteQCompleter *>(self)->take(key, call);
}

//  the method list moc wrote for QCompleter, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QCompleter() {
  return &QCompleter::staticMetaObject;
}

//  QString QCompleter::pathFromIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK10QCompleter13pathFromIndexERK11QModelIndex(
    const QCompleter *self,
    const QModelIndex *index) {
  return new QString(self->QCompleter::pathFromIndex(*index));
}

//  bool QCompleter::eventFilter(QObject *o, QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QCompleter11eventFilterEP7QObjectP6QEvent(
    QCompleter *self,
    QObject *o,
    QEvent *e) {
  return static_cast<OwnQCompleter *>(self)->OwnQCompleter::eventFilter(
      o,
      e);
}

//  bool QCompleter::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN10QCompleter5eventEP6QEvent(QCompleter *self, QEvent *a0) {
  return static_cast<OwnQCompleter *>(self)->OwnQCompleter::event(a0);
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(completer)
#if QT_CONFIG(completer)

//  QStringList QCompleter::splitPath(const QString &path) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK10QCompleter9splitPathERK7QString(
    const QCompleter *self,
    const QString *path) {
  return new QList<QString>(self->QCompleter::splitPath(*path));
}

#endif  // QT_CONFIG(completer)
#endif  // QT_CONFIG(completer)
