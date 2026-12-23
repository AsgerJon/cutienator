//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qlayoutitem.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qlayoutitem.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QWidgetItemV2 that Python can take functions over in. Every QWidgetItemV2
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QSize * (*CuteQWidgetItemV2Call0)(const void *, int *);
typedef const QSize * (*CuteQWidgetItemV2Call1)(const void *, int *);
typedef const QSize * (*CuteQWidgetItemV2Call2)(const void *, int *);
typedef int (*CuteQWidgetItemV2Call3)(const void *, int, int *);
typedef int (*CuteQWidgetItemV2Call4)(const void *, int *);
typedef bool (*CuteQWidgetItemV2Call5)(const void *, int *);
typedef void (*CuteQWidgetItemV2Call6)(const void *, const QRect *, int *);
typedef const QRect * (*CuteQWidgetItemV2Call7)(const void *, int *);
typedef void * (*CuteQWidgetItemV2Call8)(const void *, int *);
typedef bool (*CuteQWidgetItemV2Call9)(const void *, int *);
typedef int (*CuteQWidgetItemV2Call10)(const void *, int, int *);
typedef int (*CuteQWidgetItemV2Call11)(const void *, int *);
typedef void (*CuteQWidgetItemV2Call12)(const void *, int *);
typedef void * (*CuteQWidgetItemV2Call13)(const void *, int *);
typedef void * (*CuteQWidgetItemV2Call14)(const void *, int *);
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtWidgets(const void *object);
//  By hand on 2026-12-23 (the ledger's P227); see cute_layout_items.cpp.
void cuteNoteWidget(QWidgetItem *item, bool anew);
void cuteForgetWidget(const QWidgetItem *item);
bool cuteHasWidget(const QWidgetItem *item);
class CuteQWidgetItemV2 : public QWidgetItemV2 {
public:
  //  By hand on 2026-12-23 (the ledger's P227): its widget is watched.
  explicit CuteQWidgetItemV2(QWidget *widget) : QWidgetItemV2(widget) {
    cuteNoteWidget(this, true);
  }
  void *taken[15] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQWidgetItemV2() override {
    cuteForgetWidget(this);
    cuteEndOfQtWidgets(this);
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK11QLayoutItem8sizeHintEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem11minimumSizeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem11maximumSizeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem14heightForWidthEi")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem19expandingDirectionsEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem7isEmptyEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem11setGeometryERK5QRect")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem8geometryEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem6widgetEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem17hasHeightForWidthEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem21minimumHeightForWidthEi")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QLayoutItem12controlTypesEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem10invalidateEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem6layoutEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QLayoutItem10spacerItemEv")) {
      taken[14] = call;
      return true;
    }
    return false;
  }

  //  QSize QWidgetItemV2::sizeHint() const
  QSize sizeHint() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call0 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call0>(taken[0]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetItemV2::sizeHint();
  }

  //  QSize QWidgetItemV2::minimumSize() const
  QSize minimumSize() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call1 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetItemV2::minimumSize();
  }

  //  QSize QWidgetItemV2::maximumSize() const
  QSize maximumSize() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call2 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call2>(taken[2]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetItemV2::maximumSize();
  }

  //  int QWidgetItemV2::heightForWidth(int width) const
  int heightForWidth(int width) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call3 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call3>(taken[3]);
      int cuteGiven = cuteCall(this, width, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetItemV2::heightForWidth(width);
  }

  //  Qt::Orientations QWidgetItem::expandingDirections() const
  Qt::Orientations expandingDirections() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call4 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::Orientation>::fromInt(cuteGiven);
    }
    return QWidgetItem::expandingDirections();
  }

  //  bool QWidgetItem::isEmpty() const
  bool isEmpty() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call5 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call5>(taken[5]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetItem::isEmpty();
  }

  //  void QWidgetItem::setGeometry(const QRect &a0)
  void setGeometry(const QRect &a0) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call6 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call6>(taken[6]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidgetItem::setGeometry(a0);
  }

  //  QRect QWidgetItem::geometry() const
  QRect geometry() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call7 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call7>(taken[7]);
      const QRect * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QWidgetItem::geometry();
  }

  //  QWidget *QWidgetItem::widget() const
  //  By hand on 2026-12-23 (the ledger's P227): one whose widget goes tells
  //  Qt itself, which takes the item out of its layout by that address.
  QWidget *widget() const override {
    if (taken[8] && cuteHasWidget(this)) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call8 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QWidget *>(cuteGiven);
    }
    return QWidgetItem::widget();
  }

  //  bool QWidgetItem::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call9 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call9>(taken[9]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetItem::hasHeightForWidth();
  }

  //  int QWidgetItem::minimumHeightForWidth(int a0) const
  int minimumHeightForWidth(int a0) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call10 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call10>(taken[10]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidgetItem::minimumHeightForWidth(a0);
  }

  //  QSizePolicy::ControlTypes QWidgetItem::controlTypes() const
  QSizePolicy::ControlTypes controlTypes() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call11 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call11>(taken[11]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QSizePolicy::ControlType>::fromInt(cuteGiven);
    }
    return QWidgetItem::controlTypes();
  }

  //  void QLayoutItem::invalidate()
  void invalidate() override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call12 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call12>(taken[12]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QLayoutItem::invalidate();
  }

  //  QLayout *QLayoutItem::layout()
  QLayout *layout() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call13 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call13>(taken[13]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QLayout *>(cuteGiven);
    }
    return QLayoutItem::layout();
  }

  //  QSpacerItem *QLayoutItem::spacerItem()
  QSpacerItem *spacerItem() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQWidgetItemV2Call14 cuteCall = reinterpret_cast<CuteQWidgetItemV2Call14>(taken[14]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSpacerItem *>(cuteGiven);
    }
    return QLayoutItem::spacerItem();
  }
};

//  Whether an item is of the class above, and so tells of its end. By hand on
//  2026-12-23 (the ledger's P223), for cute_ends.cpp.
bool cuteTellsEnd(const QWidgetItemV2 *item) {
  return dynamic_cast<const CuteQWidgetItemV2 *>(item);
}

//  QWidgetItemV2::QWidgetItemV2(QWidget *widget)
extern "C" Q_DECL_EXPORT
QWidgetItemV2 *ritual_ZN13QWidgetItemV2C1EP7QWidget(QWidget *widget) {
  return new CuteQWidgetItemV2(widget);
}

//  QWidgetItemV2::~QWidgetItemV2()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QWidgetItemV2D1Ev(QWidgetItemV2 *self) {
  delete self;
}

//  QSize QWidgetItemV2::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QWidgetItemV28sizeHintEv(const QWidgetItemV2 *self) {
  return new QSize(self->sizeHint());
}

//  QSize QWidgetItemV2::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QWidgetItemV211minimumSizeEv(const QWidgetItemV2 *self) {
  return new QSize(self->minimumSize());
}

//  QSize QWidgetItemV2::maximumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QWidgetItemV211maximumSizeEv(const QWidgetItemV2 *self) {
  return new QSize(self->maximumSize());
}

//  int QWidgetItemV2::heightForWidth(int width) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QWidgetItemV214heightForWidthEi(
    const QWidgetItemV2 *self,
    int width) {
  return self->heightForWidth(width);
}

//  a Python function taken by a CuteQWidgetItemV2, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QWidgetItemV2(
    QWidgetItemV2 *self,
    const char *key,
    void *call) {
  return static_cast<CuteQWidgetItemV2 *>(self)->take(key, call);
}

//  the QMetaType of QWidgetItemV2, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QWidgetItemV2() {
  return new QMetaType(QMetaType::fromType<QWidgetItemV2>());
}

//  QSize QWidgetItemV2::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QWidgetItemV28sizeHintEv(const QWidgetItemV2 *self) {
  return new QSize(self->QWidgetItemV2::sizeHint());
}

//  QSize QWidgetItemV2::minimumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QWidgetItemV211minimumSizeEv(
    const QWidgetItemV2 *self) {
  return new QSize(self->QWidgetItemV2::minimumSize());
}

//  QSize QWidgetItemV2::maximumSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK13QWidgetItemV211maximumSizeEv(
    const QWidgetItemV2 *self) {
  return new QSize(self->QWidgetItemV2::maximumSize());
}

//  int QWidgetItemV2::heightForWidth(int width) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QWidgetItemV214heightForWidthEi(
    const QWidgetItemV2 *self,
    int width) {
  return self->QWidgetItemV2::heightForWidth(width);
}
