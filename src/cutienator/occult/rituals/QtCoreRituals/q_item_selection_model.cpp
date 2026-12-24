//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qitemselectionmodel.h, Qt 6.12.0. Changes made here are lost, save
//  'CuteQItemSelectionModel', 'CutePlacedQItemSelectionModel',
//  'ritual_cute_placed_size_QItemSelectionModel',
//  'ritual_cute_place_QItemSelectionModel', written by hand on 2026-12-24,
//  and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <new>
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/qstring.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QBindable>
#include <QtCore/QAbstractItemModel>

//  A QItemSelectionModel that Python can take functions over in. Every QItemSelectionModel
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall0)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall1)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall2)(const void *, const QItemSelection *, int, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall3)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall4)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
typedef void (*CuteQItemSelectionModelCall5)(const void *, int *);
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQItemSelectionModelCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQItemSelectionModelCall7)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemSelectionModelCall8)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemSelectionModelCall9)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemSelectionModelCall10)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemSelectionModelCall11)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQItemSelectionModelCall12)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQItemSelectionModel : public QItemSelectionModel {
public:
  using QItemSelectionModel::QItemSelectionModel;
  void *taken[13] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel15setCurrentIndexERK11QModelIndex6QFlagsINS_13SelectionFlagEE")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel6selectERK11QModelIndex6QFlagsINS_13SelectionFlagEE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel6selectERK14QItemSelection6QFlagsINS_13SelectionFlagEE")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel5clearEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel5resetEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
    if (!std::strcmp(key, "_ZN19QItemSelectionModel17clearCurrentIndexEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(itemmodel)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[11] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[12] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::setCurrentIndex(const QModelIndex &index,
  //      QItemSelectionModel::SelectionFlags command)
  void setCurrentIndex(
      const QModelIndex &index,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall0 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall0>(taken[0]);
      cuteCall(this, &index, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::setCurrentIndex(index, command);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::select(const QModelIndex &index,
  //      QItemSelectionModel::SelectionFlags command)
  void select(
      const QModelIndex &index,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall1 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall1>(taken[1]);
      cuteCall(this, &index, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::select(index, command);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::select(const QItemSelection &selection,
  //      QItemSelectionModel::SelectionFlags command)
  void select(
      const QItemSelection &selection,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall2 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall2>(taken[2]);
      cuteCall(this, &selection, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::select(selection, command);
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::clear()
  void clear() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall3 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::clear();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::reset()
  void reset() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall4 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::reset();
  }
#endif  // QT_CONFIG(itemmodel)

#if QT_CONFIG(itemmodel)
  //  void QItemSelectionModel::clearCurrentIndex()
  void clearCurrentIndex() override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall5 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall5>(taken[5]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QItemSelectionModel::clearCurrentIndex();
  }
#endif  // QT_CONFIG(itemmodel)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall6 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall7 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall8 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall8>(taken[8]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall9 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall9>(taken[9]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall10 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall11 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall11>(taken[11]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQItemSelectionModelCall12 cuteCall = reinterpret_cast<CuteQItemSelectionModelCall12>(taken[12]);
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

  //  By hand on 2026-12-24 (the ledger's P288): the function reading and
  //  writing the properties of the list (cuteMetaProperty of
  //  cute_slot_object), handed over by ritual_cute_set_class_properties.
  bool (*cuteMetaProperty)(QObject *, const QMetaObject *,
                           QMetaObject::Call, int, void **) = nullptr;

  //  The list QML makes for one object that adds something to it, as a
  //  property of 'Page { property int extra }', stands in front of
  //  the list of its class, as for every class moc wrote.
  const QMetaObject *metaObject() const override {
    if (cuteClassMeta && !QObject::d_ptr->metaObject)
      return cuteClassMeta;
    return QItemSelectionModel::metaObject();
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
    //  By hand on 2026-12-24: the function of the properties, and each
    //  read and write of one handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757466) {
      cuteMetaProperty = reinterpret_cast<bool (*)(
          QObject *, const QMetaObject *, QMetaObject::Call, int,
          void **)>(cuteArguments[0]);
      return 1;
    }
    if (cuteClassMeta && cuteMetaProperty
        && cuteMetaProperty(this, cuteClassMeta, cuteKind, cuteIndex,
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
    return QItemSelectionModel::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QItemSelectionModel::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QItemSelectionModel10metaObjectEv(
    const QItemSelectionModel *self) {
  return self->metaObject();
}

//  void *QItemSelectionModel::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QItemSelectionModel11qt_metacastEPKc(
    QItemSelectionModel *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QItemSelectionModel::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QItemSelectionModel11qt_metacallEN11QMetaObject4CallEiPPv(
    QItemSelectionModel *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QItemSelectionModel::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QItemSelectionModel2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QItemSelectionModel::tr(s, c, n));
}

//  QItemSelectionModel::QItemSelectionModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
QItemSelectionModel *ritual_ZN19QItemSelectionModelC1EP18QAbstractItemModel(
    QAbstractItemModel *model) {
  return new CuteQItemSelectionModel(model);
}

//  QItemSelectionModel::QItemSelectionModel(QAbstractItemModel *model,
//      QObject *parent)
extern "C" Q_DECL_EXPORT
QItemSelectionModel *ritual_ZN19QItemSelectionModelC1EP18QAbstractItemModelP7QObject(
    QAbstractItemModel *model,
    QObject *parent) {
  return new CuteQItemSelectionModel(model, parent);
}

//  By hand on 2026-12-24 (the ledger's P288): an object of a class of
//  Python made in memory QML reserved for it, for a class of Python that
//  is a type of QML. It is to QML what Qt's own 'QQmlPrivate::
//  QQmlElement' is: as it goes, QML lets go of it first, by the function
//  'end' a ritual of QtQml hands over, and its memory is given back
//  without its size, as QML keeps more behind it.
class CutePlacedQItemSelectionModel final : public CuteQItemSelectionModel {
public:
  typedef void (*CuteEnd)(QObject *);
  explicit CutePlacedQItemSelectionModel(CuteEnd end)
      : CuteQItemSelectionModel(static_cast<QAbstractItemModel *>(nullptr)),
        cuteEnd(end) {}
  ~CutePlacedQItemSelectionModel() override { cuteEnd(this); }
  static void operator delete(void *memory) { ::operator delete(memory); }
  static void operator delete(void *, void *) {}

private:
  CuteEnd cuteEnd;
};

//  How many bytes such an object takes. Where its QQmlParserStatus
//  begins is written to 'status': -1, as it has none.
extern "C" Q_DECL_EXPORT
int ritual_cute_placed_size_QItemSelectionModel(int *status) {
  *status = -1;
  return static_cast<int>(sizeof(CutePlacedQItemSelectionModel));
}

//  Makes one at 'memory' and gives its address.
extern "C" Q_DECL_EXPORT
QItemSelectionModel *ritual_cute_place_QItemSelectionModel(
    void *memory,
    void *end) {
  return new (memory) CutePlacedQItemSelectionModel(
      reinterpret_cast<CutePlacedQItemSelectionModel::CuteEnd>(end));
}

//  QItemSelectionModel::~QItemSelectionModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModelD1Ev(QItemSelectionModel *self) {
  delete self;
}

//  QModelIndex QItemSelectionModel::currentIndex() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK19QItemSelectionModel12currentIndexEv(
    const QItemSelectionModel *self) {
  return new QModelIndex(self->currentIndex());
}

//  bool QItemSelectionModel::isSelected(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel10isSelectedERK11QModelIndex(
    const QItemSelectionModel *self,
    const QModelIndex *index) {
  return self->isSelected(*index);
}

//  bool QItemSelectionModel::isRowSelected(int row, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel13isRowSelectedEiRK11QModelIndex(
    const QItemSelectionModel *self,
    int row,
    const QModelIndex *parent) {
  return self->isRowSelected(row, *parent);
}

//  bool QItemSelectionModel::isColumnSelected(int column, const QModelIndex
//      &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel16isColumnSelectedEiRK11QModelIndex(
    const QItemSelectionModel *self,
    int column,
    const QModelIndex *parent) {
  return self->isColumnSelected(column, *parent);
}

//  bool QItemSelectionModel::rowIntersectsSelection(int row, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel22rowIntersectsSelectionEiRK11QModelIndex(
    const QItemSelectionModel *self,
    int row,
    const QModelIndex *parent) {
  return self->rowIntersectsSelection(row, *parent);
}

//  bool QItemSelectionModel::columnIntersectsSelection(int column, const
//      QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel25columnIntersectsSelectionEiRK11QModelIndex(
    const QItemSelectionModel *self,
    int column,
    const QModelIndex *parent) {
  return self->columnIntersectsSelection(column, *parent);
}

//  bool QItemSelectionModel::hasSelection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QItemSelectionModel12hasSelectionEv(
    const QItemSelectionModel *self) {
  return self->hasSelection();
}

//  QModelIndexList QItemSelectionModel::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK19QItemSelectionModel15selectedIndexesEv(
    const QItemSelectionModel *self) {
  return new QList<QModelIndex>(self->selectedIndexes());
}

//  QModelIndexList QItemSelectionModel::selectedRows(int column) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK19QItemSelectionModel12selectedRowsEi(
    const QItemSelectionModel *self,
    int column) {
  return new QList<QModelIndex>(self->selectedRows(column));
}

//  QModelIndexList QItemSelectionModel::selectedColumns(int row) const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK19QItemSelectionModel15selectedColumnsEi(
    const QItemSelectionModel *self,
    int row) {
  return new QList<QModelIndex>(self->selectedColumns(row));
}

//  const QItemSelection QItemSelectionModel::selection() const
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_ZNK19QItemSelectionModel9selectionEv(
    const QItemSelectionModel *self) {
  return new QItemSelection(self->selection());
}

//  const QAbstractItemModel *QItemSelectionModel::model() const
extern "C" Q_DECL_EXPORT
const QAbstractItemModel *ritual_ZNK19QItemSelectionModel5modelEv(
    const QItemSelectionModel *self) {
  return self->model();
}

//  QAbstractItemModel *QItemSelectionModel::model()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN19QItemSelectionModel5modelEv(
    QItemSelectionModel *self) {
  return self->model();
}

//  QBindable<QAbstractItemModel *> QItemSelectionModel::bindableModel()
extern "C" Q_DECL_EXPORT
QBindable<QAbstractItemModel *> *ritual_ZN19QItemSelectionModel13bindableModelEv(
    QItemSelectionModel *self) {
  return new QBindable<QAbstractItemModel *>(self->bindableModel());
}

//  void QItemSelectionModel::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel8setModelEP18QAbstractItemModel(
    QItemSelectionModel *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  void QItemSelectionModel::setCurrentIndex(const QModelIndex &index,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel15setCurrentIndexERK11QModelIndex6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QModelIndex *index,
    int command) {
  self->setCurrentIndex(
      *index,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::select(const QModelIndex &index,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel6selectERK11QModelIndex6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QModelIndex *index,
    int command) {
  self->select(
      *index,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::select(const QItemSelection &selection,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel6selectERK14QItemSelection6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QItemSelection *selection,
    int command) {
  self->select(
      *selection,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel5clearEv(QItemSelectionModel *self) {
  self->clear();
}

//  void QItemSelectionModel::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel5resetEv(QItemSelectionModel *self) {
  self->reset();
}

//  void QItemSelectionModel::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel14clearSelectionEv(
    QItemSelectionModel *self) {
  self->clearSelection();
}

//  void QItemSelectionModel::clearCurrentIndex()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel17clearCurrentIndexEv(
    QItemSelectionModel *self) {
  self->clearCurrentIndex();
}

//  void QItemSelectionModel::selectionChanged(const QItemSelection
//      &selected, const QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel16selectionChangedERK14QItemSelectionS2_(
    QItemSelectionModel *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->selectionChanged(*selected, *deselected);
}

//  void QItemSelectionModel::currentChanged(const QModelIndex &current,
//      const QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel14currentChangedERK11QModelIndexS2_(
    QItemSelectionModel *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentChanged(*current, *previous);
}

//  void QItemSelectionModel::currentRowChanged(const QModelIndex &current,
//      const QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel17currentRowChangedERK11QModelIndexS2_(
    QItemSelectionModel *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentRowChanged(*current, *previous);
}

//  void QItemSelectionModel::currentColumnChanged(const QModelIndex
//      &current, const QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel20currentColumnChangedERK11QModelIndexS2_(
    QItemSelectionModel *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentColumnChanged(*current, *previous);
}

//  void QItemSelectionModel::modelChanged(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel12modelChangedEP18QAbstractItemModel(
    QItemSelectionModel *self,
    QAbstractItemModel *model) {
  self->modelChanged(model);
}

//  void QItemSelectionModel::emitSelectionChanged(const QItemSelection
//      &newSelection, const QItemSelection &oldSelection)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QItemSelectionModel20emitSelectionChangedERK14QItemSelectionS2_(
    QItemSelectionModel *self,
    const QItemSelection *newSelection,
    const QItemSelection *oldSelection) {
  self->emitSelectionChanged(*newSelection, *oldSelection);
}

//  a Python function taken by a CuteQItemSelectionModel, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QItemSelectionModel(
    QItemSelectionModel *self,
    const char *key,
    void *call) {
  return static_cast<CuteQItemSelectionModel *>(self)->take(key, call);
}

//  the method list moc wrote for QItemSelectionModel, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QItemSelectionModel() {
  return &QItemSelectionModel::staticMetaObject;
}

//  void QItemSelectionModel::setCurrentIndex(const QModelIndex &index,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel15setCurrentIndexERK11QModelIndex6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QModelIndex *index,
    int command) {
  self->QItemSelectionModel::setCurrentIndex(
      *index,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::select(const QModelIndex &index,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel6selectERK11QModelIndex6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QModelIndex *index,
    int command) {
  self->QItemSelectionModel::select(
      *index,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::select(const QItemSelection &selection,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel6selectERK14QItemSelection6QFlagsINS_13SelectionFlagEE(
    QItemSelectionModel *self,
    const QItemSelection *selection,
    int command) {
  self->QItemSelectionModel::select(
      *selection,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QItemSelectionModel::clear()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel5clearEv(QItemSelectionModel *self) {
  self->QItemSelectionModel::clear();
}

//  void QItemSelectionModel::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel5resetEv(QItemSelectionModel *self) {
  self->QItemSelectionModel::reset();
}

//  void QItemSelectionModel::clearCurrentIndex()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QItemSelectionModel17clearCurrentIndexEv(
    QItemSelectionModel *self) {
  self->QItemSelectionModel::clearCurrentIndex();
}

//  a QBindable<QAbstractItemModel *> a ritual of QItemSelectionModel gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QItemSelectionModel__QBindable_QAbstractItemModel(
    QBindable<QAbstractItemModel *> *self) {
  delete self;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
