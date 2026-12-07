//  Written by dev_tooling.RitualGenerator from the records of
//  QtCharts/qbarset.h, Qt 6.12.0. Changes made here are lost.
#include <QtCharts/qchartglobal.h>
#if QT_CONFIG(charts_bar_chart)
#include <QtCharts/qbarset.h>
#include <QtCore/qstring.h>
#include <QtGui/qpen.h>
#include <QtGui/qbrush.h>
#include <QtGui/qfont.h>
#include <QtGui/qcolor.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QList>

//  A QBarSet that Python can take functions over in. Every QBarSet
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarSetCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQBarSetCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarSetCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarSetCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarSetCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarSetCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQBarSetCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQBarSet : public QBarSet {
public:
  using QBarSet::QBarSet;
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
      int handled = 0;
      CuteQBarSetCall0 call = reinterpret_cast<CuteQBarSetCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQBarSetCall1 call = reinterpret_cast<CuteQBarSetCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQBarSetCall2 call = reinterpret_cast<CuteQBarSetCall2>(taken[2]);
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
      CuteQBarSetCall3 call = reinterpret_cast<CuteQBarSetCall3>(taken[3]);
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
      CuteQBarSetCall4 call = reinterpret_cast<CuteQBarSetCall4>(taken[4]);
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
      CuteQBarSetCall5 call = reinterpret_cast<CuteQBarSetCall5>(taken[5]);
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
      CuteQBarSetCall6 call = reinterpret_cast<CuteQBarSetCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QBarSet::metaObject();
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
    return QBarSet::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QBarSet::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK7QBarSet10metaObjectEv(const QBarSet *self) {
  return self->metaObject();
}

//  void *QBarSet::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN7QBarSet11qt_metacastEPKc(QBarSet *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QBarSet::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN7QBarSet11qt_metacallEN11QMetaObject4CallEiPPv(
    QBarSet *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QBarSet::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN7QBarSet2trEPKcS1_i(const char *s, const char *c, int n) {
  return new QString(QBarSet::tr(s, c, n));
}

//  QBarSet::QBarSet(const QString label, QObject *parent)
extern "C" Q_DECL_EXPORT
QBarSet *ritual_ZN7QBarSetC1E7QStringP7QObject(
    const QString *label,
    QObject *parent) {
  return new CuteQBarSet(*label, parent);
}

//  QBarSet::~QBarSet()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSetD1Ev(QBarSet *self) {
  delete self;
}

//  void QBarSet::setLabel(const QString label)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet8setLabelE7QString(
    QBarSet *self,
    const QString *label) {
  self->setLabel(*label);
}

//  QString QBarSet::label() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK7QBarSet5labelEv(const QBarSet *self) {
  return new QString(self->label());
}

//  void QBarSet::append(const qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet6appendEd(QBarSet *self, qreal value) {
  self->append(value);
}

//  void QBarSet::append(const QList<qreal> &values)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet6appendERK5QListIdE(
    QBarSet *self,
    const QList<qreal> *values) {
  self->append(*values);
}

//  QBarSet &QBarSet::operator<<(const qreal &value)
extern "C" Q_DECL_EXPORT
QBarSet *ritual_ZN7QBarSetlsERKd(QBarSet *self, qreal value) {
  return &(self->operator<<(value));
}

//  void QBarSet::insert(const int index, const qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet6insertEid(QBarSet *self, int index, qreal value) {
  self->insert(index, value);
}

//  void QBarSet::remove(const int index, const int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet6removeEii(QBarSet *self, int index, int count) {
  self->remove(index, count);
}

//  void QBarSet::replace(const int index, const qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet7replaceEid(QBarSet *self, int index, qreal value) {
  self->replace(index, value);
}

//  qreal QBarSet::at(const int index) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBarSet2atEi(const QBarSet *self, int index) {
  return self->at(index);
}

//  qreal QBarSet::operator[](const int index) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBarSetixEi(const QBarSet *self, int index) {
  return self->operator[](index);
}

//  int QBarSet::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK7QBarSet5countEv(const QBarSet *self) {
  return self->count();
}

//  qreal QBarSet::sum() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK7QBarSet3sumEv(const QBarSet *self) {
  return self->sum();
}

//  void QBarSet::setPen(const QPen &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet6setPenERK4QPen(QBarSet *self, const QPen *pen) {
  self->setPen(*pen);
}

//  QPen QBarSet::pen() const
extern "C" Q_DECL_EXPORT
QPen *ritual_ZNK7QBarSet3penEv(const QBarSet *self) {
  return new QPen(self->pen());
}

//  void QBarSet::setBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet8setBrushERK6QBrush(
    QBarSet *self,
    const QBrush *brush) {
  self->setBrush(*brush);
}

//  QBrush QBarSet::brush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK7QBarSet5brushEv(const QBarSet *self) {
  return new QBrush(self->brush());
}

//  void QBarSet::setLabelBrush(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet13setLabelBrushERK6QBrush(
    QBarSet *self,
    const QBrush *brush) {
  self->setLabelBrush(*brush);
}

//  QBrush QBarSet::labelBrush() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK7QBarSet10labelBrushEv(const QBarSet *self) {
  return new QBrush(self->labelBrush());
}

//  void QBarSet::setLabelFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12setLabelFontERK5QFont(
    QBarSet *self,
    const QFont *font) {
  self->setLabelFont(*font);
}

//  QFont QBarSet::labelFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK7QBarSet9labelFontEv(const QBarSet *self) {
  return new QFont(self->labelFont());
}

//  QColor QBarSet::color()
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN7QBarSet5colorEv(QBarSet *self) {
  return new QColor(self->color());
}

//  void QBarSet::setColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet8setColorE6QColor(QBarSet *self, const QColor *color) {
  self->setColor(*color);
}

//  QColor QBarSet::borderColor()
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN7QBarSet11borderColorEv(QBarSet *self) {
  return new QColor(self->borderColor());
}

//  void QBarSet::setBorderColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet14setBorderColorE6QColor(
    QBarSet *self,
    const QColor *color) {
  self->setBorderColor(*color);
}

//  QColor QBarSet::labelColor()
extern "C" Q_DECL_EXPORT
QColor *ritual_ZN7QBarSet10labelColorEv(QBarSet *self) {
  return new QColor(self->labelColor());
}

//  void QBarSet::setLabelColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet13setLabelColorE6QColor(
    QBarSet *self,
    const QColor *color) {
  self->setLabelColor(*color);
}

//  QColor QBarSet::selectedColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK7QBarSet13selectedColorEv(const QBarSet *self) {
  return new QColor(self->selectedColor());
}

//  void QBarSet::setSelectedColor(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet16setSelectedColorERK6QColor(
    QBarSet *self,
    const QColor *color) {
  self->setSelectedColor(*color);
}

//  bool QBarSet::isBarSelected(int index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK7QBarSet13isBarSelectedEi(const QBarSet *self, int index) {
  return self->isBarSelected(index);
}

//  void QBarSet::selectBar(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet9selectBarEi(QBarSet *self, int index) {
  self->selectBar(index);
}

//  void QBarSet::deselectBar(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet11deselectBarEi(QBarSet *self, int index) {
  self->deselectBar(index);
}

//  void QBarSet::setBarSelected(int index, bool selected)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet14setBarSelectedEib(
    QBarSet *self,
    int index,
    bool selected) {
  self->setBarSelected(index, selected);
}

//  void QBarSet::selectAllBars()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet13selectAllBarsEv(QBarSet *self) {
  self->selectAllBars();
}

//  void QBarSet::deselectAllBars()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet15deselectAllBarsEv(QBarSet *self) {
  self->deselectAllBars();
}

//  void QBarSet::selectBars(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet10selectBarsERK5QListIiE(
    QBarSet *self,
    const QList<int> *indexes) {
  self->selectBars(*indexes);
}

//  void QBarSet::deselectBars(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12deselectBarsERK5QListIiE(
    QBarSet *self,
    const QList<int> *indexes) {
  self->deselectBars(*indexes);
}

//  void QBarSet::toggleSelection(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet15toggleSelectionERK5QListIiE(
    QBarSet *self,
    const QList<int> *indexes) {
  self->toggleSelection(*indexes);
}

//  QList<int> QBarSet::selectedBars() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK7QBarSet12selectedBarsEv(const QBarSet *self) {
  return new QList<int>(self->selectedBars());
}

//  void QBarSet::clicked(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet7clickedEi(QBarSet *self, int index) {
  self->clicked(index);
}

//  void QBarSet::hovered(bool status, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet7hoveredEbi(QBarSet *self, bool status, int index) {
  self->hovered(status, index);
}

//  void QBarSet::pressed(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet7pressedEi(QBarSet *self, int index) {
  self->pressed(index);
}

//  void QBarSet::released(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet8releasedEi(QBarSet *self, int index) {
  self->released(index);
}

//  void QBarSet::doubleClicked(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet13doubleClickedEi(QBarSet *self, int index) {
  self->doubleClicked(index);
}

//  void QBarSet::penChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet10penChangedEv(QBarSet *self) {
  self->penChanged();
}

//  void QBarSet::brushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12brushChangedEv(QBarSet *self) {
  self->brushChanged();
}

//  void QBarSet::labelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12labelChangedEv(QBarSet *self) {
  self->labelChanged();
}

//  void QBarSet::labelBrushChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet17labelBrushChangedEv(QBarSet *self) {
  self->labelBrushChanged();
}

//  void QBarSet::labelFontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet16labelFontChangedEv(QBarSet *self) {
  self->labelFontChanged();
}

//  void QBarSet::colorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12colorChangedE6QColor(
    QBarSet *self,
    const QColor *color) {
  self->colorChanged(*color);
}

//  void QBarSet::borderColorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet18borderColorChangedE6QColor(
    QBarSet *self,
    const QColor *color) {
  self->borderColorChanged(*color);
}

//  void QBarSet::labelColorChanged(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet17labelColorChangedE6QColor(
    QBarSet *self,
    const QColor *color) {
  self->labelColorChanged(*color);
}

//  void QBarSet::selectedColorChanged(const QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet20selectedColorChangedERK6QColor(
    QBarSet *self,
    const QColor *color) {
  self->selectedColorChanged(*color);
}

//  void QBarSet::valuesAdded(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet11valuesAddedEii(QBarSet *self, int index, int count) {
  self->valuesAdded(index, count);
}

//  void QBarSet::valuesRemoved(int index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet13valuesRemovedEii(
    QBarSet *self,
    int index,
    int count) {
  self->valuesRemoved(index, count);
}

//  void QBarSet::valueChanged(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet12valueChangedEi(QBarSet *self, int index) {
  self->valueChanged(index);
}

//  void QBarSet::selectedBarsChanged(const QList<int> &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN7QBarSet19selectedBarsChangedERK5QListIiE(
    QBarSet *self,
    const QList<int> *indexes) {
  self->selectedBarsChanged(*indexes);
}

//  a Python function taken by a CuteQBarSet, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QBarSet(QBarSet *self, const char *key, void *call) {
  return static_cast<CuteQBarSet *>(self)->take(key, call);
}

//  the method list moc wrote for QBarSet, for the extra method lists of the
//      classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QBarSet() {
  return &QBarSet::staticMetaObject;
}

//  QList<QBarSet *>::QList()
extern "C" Q_DECL_EXPORT
QList<QBarSet *> *ritual_list_make_QBarSet_ptr() {
  return new QList<QBarSet *>();
}

//  void QList<QBarSet *>::append(const QBarSet * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QBarSet_ptr(QList<QBarSet *> *self, QBarSet *element) {
  self->append(element);
}

//  qsizetype QList<QBarSet *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QBarSet_ptr(const QList<QBarSet *> *self) {
  return self->size();
}

//  const QBarSet * &QList<QBarSet *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QBarSet *ritual_list_at_QBarSet_ptr(
    const QList<QBarSet *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QBarSet *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QBarSet_ptr(QList<QBarSet *> *self) {
  delete self;
}

//  a QList<int> a ritual of QBarSet gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QBarSet__QList_int(QList<int> *self) {
  delete self;
}

#endif  // QT_CONFIG(charts_bar_chart)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(charts_bar_chart)

//  the QMetaType of QList<QBarSet *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QBarSet_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QBarSet *>>());
}

//  the QMetaSequence of QList<QBarSet *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QBarSet_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QBarSet *>>());
}

#endif  // QT_CONFIG(charts_bar_chart)
