//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/layoutdecoration.h, Qt 6.12.0. Changes made here are lost,
//  save 'ritual_cute_layout_insert_widget', written by hand on 2026-12-06,
//  and currentCell of CuteQDesignerLayoutDecorationExtension with its
//  typedef and its place in take, and
//  'ritual_ZN34QDesignerLayoutDecorationExtensionC1Ev', written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <QtDesigner/layoutdecoration.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/QPair>

//  A QDesignerLayoutDecorationExtension that Python can take functions over in. Every QDesignerLayoutDecorationExtension
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QWidget *> * (*CuteQDesignerLayoutDecorationExtensionCall0)(const void *, QLayout *, int *);
typedef const QRect * (*CuteQDesignerLayoutDecorationExtensionCall1)(const void *, int, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall2)(const void *, QWidget *, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall3)(const void *, QLayoutItem *, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall4)(const void *, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall5)(const void *, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall6)(const void *, QWidget *, const QPair<int, int> *, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall7)(const void *, QWidget *, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall8)(const void *, int, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall9)(const void *, int, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall10)(const void *, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall11)(const void *, const QPoint *, int *);
typedef int (*CuteQDesignerLayoutDecorationExtensionCall12)(const void *, int, int, int *);
typedef void (*CuteQDesignerLayoutDecorationExtensionCall13)(const void *, const QPoint *, int, int *);
//  Written by hand on 2026-12-12: currentCell hands Python the places of
//  the row and the column, which the Python function gives back as the
//  tuple '(row, column)'; see 'CuteMixin._writeReferences'.
typedef void (*CuteQDesignerLayoutDecorationExtensionCall14)(
    const void *, int *, int *, int *);
class CuteQDesignerLayoutDecorationExtension : public QDesignerLayoutDecorationExtension {
public:
  using QDesignerLayoutDecorationExtension::QDesignerLayoutDecorationExtension;
  void *taken[15] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension7widgetsEP7QLayout")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension8itemInfoEi")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension7indexOfEP7QWidget")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension7indexOfEP11QLayoutItem")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension17currentInsertModeEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension12currentIndexEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension12insertWidgetEP7QWidgetRKSt4pairIiiE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension12removeWidgetEP7QWidget")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension9insertRowEi")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension12insertColumnEi")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension8simplifyEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension10findItemAtERK6QPoint")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension10findItemAtEii")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN34QDesignerLayoutDecorationExtension15adjustIndicatorERK6QPointi")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK34QDesignerLayoutDecorationExtension11currentCellEv")) {
      taken[14] = call;
      return true;
    }
    return false;
  }

  //  QList<QWidget *> QDesignerLayoutDecorationExtension::widgets(QLayout
  //      *layout) const
  QList<QWidget *> widgets(QLayout *layout) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall0 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall0>(taken[0]);
      const QList<QWidget *> * cuteGiven = cuteCall(this, layout, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }

  //  QRect QDesignerLayoutDecorationExtension::itemInfo(int index) const
  QRect itemInfo(int index) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall1 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall1>(taken[1]);
      const QRect * cuteGiven = cuteCall(this, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRect();
  }

  //  int QDesignerLayoutDecorationExtension::indexOf(QWidget *widget)
  //      const
  int indexOf(QWidget *widget) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall2 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall2>(taken[2]);
      int cuteGiven = cuteCall(this, widget, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  int QDesignerLayoutDecorationExtension::indexOf(QLayoutItem *item)
  //      const
  int indexOf(QLayoutItem *item) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall3 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall3>(taken[3]);
      int cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  InsertMode QDesignerLayoutDecorationExtension::currentInsertMode()
  //      const
  QDesignerLayoutDecorationExtension::InsertMode currentInsertMode() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall4 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QDesignerLayoutDecorationExtension::InsertMode>(cuteGiven);
    }
    return QDesignerLayoutDecorationExtension::InsertMode();
  }

  //  int QDesignerLayoutDecorationExtension::currentIndex() const
  int currentIndex() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall5 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  QPair<int, int> QDesignerLayoutDecorationExtension::currentCell()
  //      const
  //  Written by hand on 2026-12-12. Qt has no function of its own here:
  //  without an answer from Python, the cell is (0, 0).
  QPair<int, int> currentCell() const override {
    if (taken[14]) {
      int cuteHandled = 0;
      int cuteRow = 0;
      int cuteColumn = 0;
      CuteQDesignerLayoutDecorationExtensionCall14 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall14>(taken[14]);
      cuteCall(this, &cuteRow, &cuteColumn, &cuteHandled);
      if (cuteHandled) return QPair<int, int>(cuteRow, cuteColumn);
    }
    return QPair<int, int>();
  }

  //  void QDesignerLayoutDecorationExtension::insertWidget(QWidget
  //      *widget, const QPair<int, int> &cell)
  void insertWidget(QWidget *widget, const QPair<int, int> &cell) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall6 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall6>(taken[6]);
      cuteCall(this, widget, &cell, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerLayoutDecorationExtension::removeWidget(QWidget
  //      *widget)
  void removeWidget(QWidget *widget) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall7 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall7>(taken[7]);
      cuteCall(this, widget, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerLayoutDecorationExtension::insertRow(int row)
  void insertRow(int row) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall8 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall8>(taken[8]);
      cuteCall(this, row, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerLayoutDecorationExtension::insertColumn(int column)
  void insertColumn(int column) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall9 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall9>(taken[9]);
      cuteCall(this, column, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void QDesignerLayoutDecorationExtension::simplify()
  void simplify() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall10 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  int QDesignerLayoutDecorationExtension::findItemAt(const QPoint &pos)
  //      const
  int findItemAt(const QPoint &pos) const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall11 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  int QDesignerLayoutDecorationExtension::findItemAt(int row, int
  //      column) const
  int findItemAt(int row, int column) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall12 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall12>(taken[12]);
      int cuteGiven = cuteCall(this, row, column, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }

  //  void QDesignerLayoutDecorationExtension::adjustIndicator(const QPoint
  //      &pos, int index)
  void adjustIndicator(const QPoint &pos, int index) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQDesignerLayoutDecorationExtensionCall13 cuteCall = reinterpret_cast<CuteQDesignerLayoutDecorationExtensionCall13>(taken[13]);
      cuteCall(this, &pos, index, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QDesignerLayoutDecorationExtension::~QDesignerLayoutDecorationExtension()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtensionD1Ev(
    QDesignerLayoutDecorationExtension *self) {
  delete self;
}

//  QList<QWidget *> QDesignerLayoutDecorationExtension::widgets(QLayout
//      *layout) const
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZNK34QDesignerLayoutDecorationExtension7widgetsEP7QLayout(
    const QDesignerLayoutDecorationExtension *self,
    QLayout *layout) {
  return new QList<QWidget *>(self->widgets(layout));
}

//  QRect QDesignerLayoutDecorationExtension::itemInfo(int index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK34QDesignerLayoutDecorationExtension8itemInfoEi(
    const QDesignerLayoutDecorationExtension *self,
    int index) {
  return new QRect(self->itemInfo(index));
}

//  int QDesignerLayoutDecorationExtension::indexOf(QWidget *widget) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QDesignerLayoutDecorationExtension7indexOfEP7QWidget(
    const QDesignerLayoutDecorationExtension *self,
    QWidget *widget) {
  return self->indexOf(widget);
}

//  int QDesignerLayoutDecorationExtension::indexOf(QLayoutItem *item) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QDesignerLayoutDecorationExtension7indexOfEP11QLayoutItem(
    const QDesignerLayoutDecorationExtension *self,
    QLayoutItem *item) {
  return self->indexOf(item);
}

//  InsertMode QDesignerLayoutDecorationExtension::currentInsertMode() const
extern "C" Q_DECL_EXPORT
QDesignerLayoutDecorationExtension::InsertMode ritual_ZNK34QDesignerLayoutDecorationExtension17currentInsertModeEv(
    const QDesignerLayoutDecorationExtension *self) {
  return self->currentInsertMode();
}

//  int QDesignerLayoutDecorationExtension::currentIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QDesignerLayoutDecorationExtension12currentIndexEv(
    const QDesignerLayoutDecorationExtension *self) {
  return self->currentIndex();
}

//  QPair<int, int> QDesignerLayoutDecorationExtension::currentCell() const
extern "C" Q_DECL_EXPORT
QPair<int, int> *ritual_ZNK34QDesignerLayoutDecorationExtension11currentCellEv(
    const QDesignerLayoutDecorationExtension *self) {
  return new QPair<int, int>(self->currentCell());
}

//  void QDesignerLayoutDecorationExtension::insertWidget(QWidget *widget,
//      const QPair<int, int> &cell)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension12insertWidgetEP7QWidgetRKSt4pairIiiE(
    QDesignerLayoutDecorationExtension *self,
    QWidget *widget,
    const QPair<int, int> *cell) {
  self->insertWidget(widget, *cell);
}

//  void QDesignerLayoutDecorationExtension::removeWidget(QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension12removeWidgetEP7QWidget(
    QDesignerLayoutDecorationExtension *self,
    QWidget *widget) {
  self->removeWidget(widget);
}

//  void QDesignerLayoutDecorationExtension::insertRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension9insertRowEi(
    QDesignerLayoutDecorationExtension *self,
    int row) {
  self->insertRow(row);
}

//  void QDesignerLayoutDecorationExtension::insertColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension12insertColumnEi(
    QDesignerLayoutDecorationExtension *self,
    int column) {
  self->insertColumn(column);
}

//  void QDesignerLayoutDecorationExtension::simplify()
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension8simplifyEv(
    QDesignerLayoutDecorationExtension *self) {
  self->simplify();
}

//  int QDesignerLayoutDecorationExtension::findItemAt(const QPoint &pos)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QDesignerLayoutDecorationExtension10findItemAtERK6QPoint(
    const QDesignerLayoutDecorationExtension *self,
    const QPoint *pos) {
  return self->findItemAt(*pos);
}

//  int QDesignerLayoutDecorationExtension::findItemAt(int row, int column)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK34QDesignerLayoutDecorationExtension10findItemAtEii(
    const QDesignerLayoutDecorationExtension *self,
    int row,
    int column) {
  return self->findItemAt(row, column);
}

//  void QDesignerLayoutDecorationExtension::adjustIndicator(const QPoint
//      &pos, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN34QDesignerLayoutDecorationExtension15adjustIndicatorERK6QPointi(
    QDesignerLayoutDecorationExtension *self,
    const QPoint *pos,
    int index) {
  self->adjustIndicator(*pos, index);
}

//  a Python function taken by a CuteQDesignerLayoutDecorationExtension, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerLayoutDecorationExtension(
    QDesignerLayoutDecorationExtension *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerLayoutDecorationExtension *>(self)->take(key, call);
}

//  a QPair<int, int> a ritual of QDesignerLayoutDecorationExtension gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QDesignerLayoutDecorationExtension__QPair_int_int(
    QPair<int, int> *self) {
  delete self;
}

//  Added by hand on 2026-12-06, for
//  QDesignerLayoutDecorationExtension.insertWidget: Qt's 'void
//  QDesignerLayoutDecorationExtension::insertWidget(QWidget *widget, const
//  QPair<int, int> &cell)' with the cell as its two numbers, the row and the
//  column. Python has no C++ QPair to hand over, so the QPair Qt takes is
//  made here of the two; the function is virtual, so Qt runs that of the
//  extension Qt Designer made.
extern "C" Q_DECL_EXPORT
void ritual_cute_layout_insert_widget(
    QDesignerLayoutDecorationExtension *self,
    QWidget *widget,
    int row,
    int column) {
  self->insertWidget(widget, QPair<int, int>(row, column));
}

//  Added by hand on 2026-12-12: the Cute++ class fills in every function
//  QDesignerLayoutDecorationExtension leaves open, currentCell among them,
//  so Python makes one of it.
//  QDesignerLayoutDecorationExtension::QDesignerLayoutDecorationExtension()
extern "C" Q_DECL_EXPORT
QDesignerLayoutDecorationExtension *ritual_ZN34QDesignerLayoutDecorationExtensionC1Ev() {
  return new CuteQDesignerLayoutDecorationExtension();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDesignerLayoutDecorationExtension, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerLayoutDecorationExtension() {
  return new QMetaType(QMetaType::fromType<QDesignerLayoutDecorationExtension>());
}
