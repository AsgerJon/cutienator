//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qfscompleter_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(fscompleter)
#if QT_CONFIG(fscompleter)
#include <QtWidgets/6.12.0/QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/6.12.0/QtWidgets/private/qfscompleter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qstring.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QFSCompleter that Python can take functions over in. Every QFSCompleter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(completer)
#if QT_CONFIG(fscompleter)
typedef QString * (*CuteQFSCompleterCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(completer)
#if QT_CONFIG(completer)
#if QT_CONFIG(fscompleter)
typedef const QList<QString> * (*CuteQFSCompleterCall1)(const void *, const QString *, int *);
#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(completer)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
typedef bool (*CuteQFSCompleterCall2)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
typedef bool (*CuteQFSCompleterCall3)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(completer)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFSCompleterCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFSCompleterCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFSCompleterCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFSCompleterCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQFSCompleterCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQFSCompleter : public QFSCompleter {
public:
  using QFSCompleter::QFSCompleter;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(completer)
#if QT_CONFIG(fscompleter)
    if (!std::strcmp(key, "_ZNK10QCompleter13pathFromIndexERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(completer)
#if QT_CONFIG(completer)
#if QT_CONFIG(fscompleter)
    if (!std::strcmp(key, "_ZNK10QCompleter9splitPathERK7QString")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(fscompleter)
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
#if QT_CONFIG(fscompleter)
  //  QString QFSCompleter::pathFromIndex(const QModelIndex &index) const
  QString pathFromIndex(const QModelIndex &index) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFSCompleterCall0 cuteCall = reinterpret_cast<CuteQFSCompleterCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFSCompleter::pathFromIndex(index);
  }
#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(completer)

#if QT_CONFIG(completer)
#if QT_CONFIG(fscompleter)
  //  QStringList QFSCompleter::splitPath(const QString &path) const
  QStringList splitPath(const QString &path) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFSCompleterCall1 cuteCall = reinterpret_cast<CuteQFSCompleterCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &path, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFSCompleter::splitPath(path);
  }
#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(completer)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(completer)
  //  bool QCompleter::eventFilter(QObject *o, QEvent *e)
  bool eventFilter(QObject *o, QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFSCompleterCall2 cuteCall = reinterpret_cast<CuteQFSCompleterCall2>(taken[2]);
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
      CuteQFSCompleterCall3 cuteCall = reinterpret_cast<CuteQFSCompleterCall3>(taken[3]);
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
      CuteQFSCompleterCall4 cuteCall = reinterpret_cast<CuteQFSCompleterCall4>(taken[4]);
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
      CuteQFSCompleterCall5 cuteCall = reinterpret_cast<CuteQFSCompleterCall5>(taken[5]);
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
      CuteQFSCompleterCall6 cuteCall = reinterpret_cast<CuteQFSCompleterCall6>(taken[6]);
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
      CuteQFSCompleterCall7 cuteCall = reinterpret_cast<CuteQFSCompleterCall7>(taken[7]);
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
      CuteQFSCompleterCall8 cuteCall = reinterpret_cast<CuteQFSCompleterCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QFSCompleter::metaObject();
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
    return QFSCompleter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  QFSCompleter::QFSCompleter(QFileSystemModel *model, QObject *parent)
extern "C" Q_DECL_EXPORT
QFSCompleter *ritual_ZN12QFSCompleterC1EP16QFileSystemModelP7QObject(
    QFileSystemModel *model,
    QObject *parent) {
  return new CuteQFSCompleter(model, parent);
}

//  QString QFSCompleter::pathFromIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QFSCompleter13pathFromIndexERK11QModelIndex(
    const QFSCompleter *self,
    const QModelIndex *index) {
  return new QString(self->pathFromIndex(*index));
}

//  QStringList QFSCompleter::splitPath(const QString &path) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QFSCompleter9splitPathERK7QString(
    const QFSCompleter *self,
    const QString *path) {
  return new QList<QString>(self->splitPath(*path));
}

//  a Python function taken by a CuteQFSCompleter, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFSCompleter(
    QFSCompleter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFSCompleter *>(self)->take(key, call);
}

//  the method list moc wrote for QFSCompleter, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QFSCompleter() {
  return &QFSCompleter::staticMetaObject;
}

//  QString QFSCompleter::pathFromIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK12QFSCompleter13pathFromIndexERK11QModelIndex(
    const QFSCompleter *self,
    const QModelIndex *index) {
  return new QString(self->QFSCompleter::pathFromIndex(*index));
}

#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(fscompleter)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(fscompleter)
#if QT_CONFIG(fscompleter)

//  reads the data member QAbstractProxyModel * QFSCompleter::proxyModel
extern "C" Q_DECL_EXPORT
QAbstractProxyModel *ritual_get_12QFSCompleter10proxyModel(
    QFSCompleter *self) {
  return self->proxyModel;
}

//  writes the data member QAbstractProxyModel * QFSCompleter::proxyModel
extern "C" Q_DECL_EXPORT
void ritual_set_12QFSCompleter10proxyModel(
    QFSCompleter *self,
    QAbstractProxyModel *value) {
  self->proxyModel = value;
}

//  reads the data member QFileSystemModel * QFSCompleter::sourceModel
extern "C" Q_DECL_EXPORT
QFileSystemModel *ritual_get_12QFSCompleter11sourceModel(
    QFSCompleter *self) {
  return self->sourceModel;
}

//  writes the data member QFileSystemModel * QFSCompleter::sourceModel
extern "C" Q_DECL_EXPORT
void ritual_set_12QFSCompleter11sourceModel(
    QFSCompleter *self,
    QFileSystemModel *value) {
  self->sourceModel = value;
}

#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(fscompleter)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(fscompleter)
#if QT_CONFIG(fscompleter)

//  QStringList QFSCompleter::splitPath(const QString &path) const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK12QFSCompleter9splitPathERK7QString(
    const QFSCompleter *self,
    const QString *path) {
  return new QList<QString>(self->QFSCompleter::splitPath(*path));
}

#endif  // QT_CONFIG(fscompleter)
#endif  // QT_CONFIG(fscompleter)
