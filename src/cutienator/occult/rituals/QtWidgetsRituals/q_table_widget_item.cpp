//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtablewidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#include <QtWidgets/qtablewidget.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qfont.h>
#include <QtGui/qbrush.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QTableWidgetItem that Python can take functions over in. Every QTableWidgetItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(tablewidget)
typedef void * (*CuteQTableWidgetItemCall0)(const void *, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
typedef const QVariant * (*CuteQTableWidgetItemCall1)(const void *, int, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
typedef void (*CuteQTableWidgetItemCall2)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQTableWidgetItemCall3)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQTableWidgetItemCall4)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)
//  By hand on 2026-12-23 (the ledger's P225): sorting asks the program.
typedef bool (*CuteQTableWidgetItemCallLess)(const void *, const void *, int *);
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtWidgets(const void *object);
//  By hand on 2026-12-23 (the ledger's P227); see cute_item_order.cpp.
#include <functional>
#include <typeinfo>
bool cuteOrderKept();
void cuteOrderForget();
void cuteOrderEnter();
void cuteOrderLeave();
bool cuteOrderOf(
    const void *mine, const void *other, const std::function<bool()> &ask);
class CuteQTableWidgetItem : public QTableWidgetItem {
public:
  using QTableWidgetItem::QTableWidgetItem;
  CuteQTableWidgetItem(const QTableWidgetItem & other) : QTableWidgetItem(other) {}
  void *taken[6] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQTableWidgetItem() override { cuteEndOfQtWidgets(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK16QTableWidgetItem5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK16QTableWidgetItem4dataEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZN16QTableWidgetItem7setDataEiRK8QVariant")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZN16QTableWidgetItem4readER11QDataStream")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZNK16QTableWidgetItem5writeER11QDataStream")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK16QTableWidgetItemltERKS_")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  bool QTableWidgetItem::operator<(const QTableWidgetItem &other) const, by
  //  hand on 2026-12-23 (the ledger's P225): the '__lt__' of the program.
  bool operator<(const QTableWidgetItem &other) const override {
    //  The same question gets the same answer while a sort runs, where Python
    //  is asked, for the order or for the data. By hand on 2026-12-23 (the
    //  ledger's P227).
    if (!taken[5] && !taken[1] && !cuteOrderKept() && !(
            typeid(other) == typeid(CuteQTableWidgetItem) &&
            static_cast<const CuteQTableWidgetItem &>(other).taken[1]))
      return QTableWidgetItem::operator<(other);
    return cuteOrderOf(this, &other, [&] { return cuteLess(other); });
  }

  //  What the program answers, or Qt.
  bool cuteLess(const QTableWidgetItem &other) const {
    if (taken[5]) {
      int cuteHandled = 0;
      auto cuteCall = reinterpret_cast<CuteQTableWidgetItemCallLess>(taken[5]);
      const bool cuteGiven = cuteCall(this, &other, &cuteHandled);
      if (cuteHandled)
        return cuteGiven;
    }
    return QTableWidgetItem::operator<(other);
  }

#if QT_CONFIG(tablewidget)
  //  QTableWidgetItem *QTableWidgetItem::clone() const
  QTableWidgetItem *clone() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTableWidgetItemCall0 cuteCall = reinterpret_cast<CuteQTableWidgetItemCall0>(taken[0]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QTableWidgetItem *>(cuteGiven);
    }
    //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
    return new CuteQTableWidgetItem(*this);
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
  //  QVariant QTableWidgetItem::data(int role) const
  QVariant data(int role) const override {
    if (taken[1]) {
      //  Qt's own 'operator<' of another item may ask this, in the middle of
      //  a sort. By hand on 2026-12-23 (the ledger's P227).
      cuteOrderEnter();
      int cuteHandled = 0;
      CuteQTableWidgetItemCall1 cuteCall = reinterpret_cast<CuteQTableWidgetItemCall1>(taken[1]);
      const QVariant * cuteGiven = cuteCall(this, role, &cuteHandled);
      cuteOrderLeave();
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableWidgetItem::data(role);
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
  //  void QTableWidgetItem::setData(int role, const QVariant &value)
  void setData(int role, const QVariant &value) override {
    //  By hand on 2026-12-23 (the ledger's P227): another order from here on.
    cuteOrderForget();
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTableWidgetItemCall2 cuteCall = reinterpret_cast<CuteQTableWidgetItemCall2>(taken[2]);
      cuteCall(this, role, &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableWidgetItem::setData(role, value);
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
  //  void QTableWidgetItem::read(QDataStream &in)
  void read(QDataStream &in) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTableWidgetItemCall3 cuteCall = reinterpret_cast<CuteQTableWidgetItemCall3>(taken[3]);
      cuteCall(this, &in, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableWidgetItem::read(in);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
#if !defined(QT_NO_DATASTREAM)
  //  void QTableWidgetItem::write(QDataStream &out) const
  void write(QDataStream &out) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTableWidgetItemCall4 cuteCall = reinterpret_cast<CuteQTableWidgetItemCall4>(taken[4]);
      cuteCall(this, &out, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableWidgetItem::write(out);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(tablewidget)
};

//  Whether an item is of the class above, and so tells of its end. By hand on
//  2026-12-23 (the ledger's P223), for cute_ends.cpp.
bool cuteTellsEnd(const QTableWidgetItem *item) {
  return dynamic_cast<const CuteQTableWidgetItem *>(item);
}

//  QTableWidgetItem::QTableWidgetItem(int type)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN16QTableWidgetItemC1Ei(int type) {
  return new CuteQTableWidgetItem(type);
}

//  QTableWidgetItem::QTableWidgetItem(const QString &text, int type)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN16QTableWidgetItemC1ERK7QStringi(
    const QString *text,
    int type) {
  return new CuteQTableWidgetItem(*text, type);
}

//  QTableWidgetItem::QTableWidgetItem(const QIcon &icon, const QString
//      &text, int type)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN16QTableWidgetItemC1ERK5QIconRK7QStringi(
    const QIcon *icon,
    const QString *text,
    int type) {
  return new CuteQTableWidgetItem(*icon, *text, type);
}

//  QTableWidgetItem::QTableWidgetItem(const QTableWidgetItem &other)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN16QTableWidgetItemC1ERKS_(
    const QTableWidgetItem *other) {
  return new CuteQTableWidgetItem(*other);
}

//  QTableWidgetItem::~QTableWidgetItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItemD1Ev(QTableWidgetItem *self) {
  delete self;
}

//  QTableWidgetItem *QTableWidgetItem::clone() const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK16QTableWidgetItem5cloneEv(
    const QTableWidgetItem *self) {
  return self->clone();
}

//  QTableWidget *QTableWidgetItem::tableWidget() const
extern "C" Q_DECL_EXPORT
QTableWidget *ritual_ZNK16QTableWidgetItem11tableWidgetEv(
    const QTableWidgetItem *self) {
  return self->tableWidget();
}

//  int QTableWidgetItem::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QTableWidgetItem3rowEv(const QTableWidgetItem *self) {
  return self->row();
}

//  int QTableWidgetItem::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QTableWidgetItem6columnEv(const QTableWidgetItem *self) {
  return self->column();
}

//  void QTableWidgetItem::setSelected(bool select)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem11setSelectedEb(
    QTableWidgetItem *self,
    bool select) {
  self->setSelected(select);
}

//  bool QTableWidgetItem::isSelected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QTableWidgetItem10isSelectedEv(
    const QTableWidgetItem *self) {
  return self->isSelected();
}

//  Qt::ItemFlags QTableWidgetItem::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QTableWidgetItem5flagsEv(const QTableWidgetItem *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QTableWidgetItem::setFlags(Qt::ItemFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem8setFlagsE6QFlagsIN2Qt8ItemFlagEE(
    QTableWidgetItem *self,
    int flags) {
  self->setFlags(QFlags<Qt::ItemFlag>::fromInt(flags));
}

//  QString QTableWidgetItem::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QTableWidgetItem4textEv(const QTableWidgetItem *self) {
  return new QString(self->text());
}

//  void QTableWidgetItem::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem7setTextERK7QString(
    QTableWidgetItem *self,
    const QString *text) {
  self->setText(*text);
}

//  QIcon QTableWidgetItem::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK16QTableWidgetItem4iconEv(const QTableWidgetItem *self) {
  return new QIcon(self->icon());
}

//  void QTableWidgetItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem7setIconERK5QIcon(
    QTableWidgetItem *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  QString QTableWidgetItem::statusTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QTableWidgetItem9statusTipEv(
    const QTableWidgetItem *self) {
  return new QString(self->statusTip());
}

//  void QTableWidgetItem::setStatusTip(const QString &statusTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem12setStatusTipERK7QString(
    QTableWidgetItem *self,
    const QString *statusTip) {
  self->setStatusTip(*statusTip);
}

#if QT_CONFIG(tooltip)
//  QString QTableWidgetItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QTableWidgetItem7toolTipEv(
    const QTableWidgetItem *self) {
  return new QString(self->toolTip());
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  void QTableWidgetItem::setToolTip(const QString &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem10setToolTipERK7QString(
    QTableWidgetItem *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(whatsthis)
//  QString QTableWidgetItem::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK16QTableWidgetItem9whatsThisEv(
    const QTableWidgetItem *self) {
  return new QString(self->whatsThis());
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(whatsthis)
//  void QTableWidgetItem::setWhatsThis(const QString &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem12setWhatsThisERK7QString(
    QTableWidgetItem *self,
    const QString *whatsThis) {
  self->setWhatsThis(*whatsThis);
}
#endif  // QT_CONFIG(whatsthis)

//  QFont QTableWidgetItem::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK16QTableWidgetItem4fontEv(const QTableWidgetItem *self) {
  return new QFont(self->font());
}

//  void QTableWidgetItem::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem7setFontERK5QFont(
    QTableWidgetItem *self,
    const QFont *font) {
  self->setFont(*font);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  int QTableWidgetItem::textAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QTableWidgetItem13textAlignmentEv(
    const QTableWidgetItem *self) {
  return self->textAlignment();
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_DEPRECATED_SINCE(6, 4)
//  void QTableWidgetItem::setTextAlignment(int alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem16setTextAlignmentEi(
    QTableWidgetItem *self,
    int alignment) {
  self->setTextAlignment(alignment);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

#if QT_DEPRECATED_SINCE(6, 4)
//  void QTableWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem16setTextAlignmentEN2Qt13AlignmentFlagE(
    QTableWidgetItem *self,
    Qt::AlignmentFlag alignment) {
  self->setTextAlignment(alignment);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

//  void QTableWidgetItem::setTextAlignment(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem16setTextAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QTableWidgetItem *self,
    int alignment) {
  self->setTextAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  QBrush QTableWidgetItem::background() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK16QTableWidgetItem10backgroundEv(
    const QTableWidgetItem *self) {
  return new QBrush(self->background());
}

//  void QTableWidgetItem::setBackground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem13setBackgroundERK6QBrush(
    QTableWidgetItem *self,
    const QBrush *brush) {
  self->setBackground(*brush);
}

//  QBrush QTableWidgetItem::foreground() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK16QTableWidgetItem10foregroundEv(
    const QTableWidgetItem *self) {
  return new QBrush(self->foreground());
}

//  void QTableWidgetItem::setForeground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem13setForegroundERK6QBrush(
    QTableWidgetItem *self,
    const QBrush *brush) {
  self->setForeground(*brush);
}

//  Qt::CheckState QTableWidgetItem::checkState() const
extern "C" Q_DECL_EXPORT
Qt::CheckState ritual_ZNK16QTableWidgetItem10checkStateEv(
    const QTableWidgetItem *self) {
  return self->checkState();
}

//  void QTableWidgetItem::setCheckState(Qt::CheckState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem13setCheckStateEN2Qt10CheckStateE(
    QTableWidgetItem *self,
    Qt::CheckState state) {
  self->setCheckState(state);
}

//  QSize QTableWidgetItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK16QTableWidgetItem8sizeHintEv(
    const QTableWidgetItem *self) {
  return new QSize(self->sizeHint());
}

//  void QTableWidgetItem::setSizeHint(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem11setSizeHintERK5QSize(
    QTableWidgetItem *self,
    const QSize *size) {
  self->setSizeHint(*size);
}

//  QVariant QTableWidgetItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK16QTableWidgetItem4dataEi(
    const QTableWidgetItem *self,
    int role) {
  return new QVariant(self->data(role));
}

//  void QTableWidgetItem::setData(int role, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem7setDataEiRK8QVariant(
    QTableWidgetItem *self,
    int role,
    const QVariant *value) {
  self->setData(role, *value);
}

//  bool QTableWidgetItem::operator<(const QTableWidgetItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK16QTableWidgetItemltERKS_(
    const QTableWidgetItem *self,
    const QTableWidgetItem *other) {
  return self->operator<(*other);
}

//  The same, of just the class of Qt, by hand on 2026-12-23 (the ledger's
//  P225): what 'super().__lt__(other)' runs.
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK16QTableWidgetItemltERKS_(
    const QTableWidgetItem *self, const QTableWidgetItem *other) {
  return self->QTableWidgetItem::operator<(*other);
}

#if !defined(QT_NO_DATASTREAM)
//  void QTableWidgetItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QTableWidgetItem4readER11QDataStream(
    QTableWidgetItem *self,
    QDataStream *in) {
  self->read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QTableWidgetItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16QTableWidgetItem5writeER11QDataStream(
    const QTableWidgetItem *self,
    QDataStream *out) {
  self->write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QTableWidgetItem &QTableWidgetItem::operator=(const QTableWidgetItem
//      &other)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN16QTableWidgetItemaSERKS_(
    QTableWidgetItem *self,
    const QTableWidgetItem *other) {
  return &(self->operator=(*other));
}

//  int QTableWidgetItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK16QTableWidgetItem4typeEv(const QTableWidgetItem *self) {
  return self->type();
}

//  a Python function taken by a CuteQTableWidgetItem, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTableWidgetItem(
    QTableWidgetItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTableWidgetItem *>(self)->take(key, call);
}

//  the QMetaType of QTableWidgetItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTableWidgetItem() {
  return new QMetaType(QMetaType::fromType<QTableWidgetItem>());
}

//  QTableWidgetItem *QTableWidgetItem::clone() const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_own_ZNK16QTableWidgetItem5cloneEv(
    const QTableWidgetItem *self) {
  //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
  return new CuteQTableWidgetItem(*self);
}

//  QVariant QTableWidgetItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK16QTableWidgetItem4dataEi(
    const QTableWidgetItem *self,
    int role) {
  return new QVariant(self->QTableWidgetItem::data(role));
}

//  void QTableWidgetItem::setData(int role, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QTableWidgetItem7setDataEiRK8QVariant(
    QTableWidgetItem *self,
    int role,
    const QVariant *value) {
  self->QTableWidgetItem::setData(role, *value);
}

#if !defined(QT_NO_DATASTREAM)
//  void QTableWidgetItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN16QTableWidgetItem4readER11QDataStream(
    QTableWidgetItem *self,
    QDataStream *in) {
  self->QTableWidgetItem::read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QTableWidgetItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK16QTableWidgetItem5writeER11QDataStream(
    const QTableWidgetItem *self,
    QDataStream *out) {
  self->QTableWidgetItem::write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QList<QTableWidgetItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<QTableWidgetItem *> *ritual_list_make_QTableWidgetItem_ptr() {
  return new QList<QTableWidgetItem *>();
}

//  void QList<QTableWidgetItem *>::append(const QTableWidgetItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTableWidgetItem_ptr(
    QList<QTableWidgetItem *> *self,
    QTableWidgetItem *element) {
  self->append(element);
}

//  qsizetype QList<QTableWidgetItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTableWidgetItem_ptr(
    const QList<QTableWidgetItem *> *self) {
  return self->size();
}

//  const QTableWidgetItem * &QList<QTableWidgetItem *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_list_at_QTableWidgetItem_ptr(
    const QList<QTableWidgetItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QTableWidgetItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTableWidgetItem_ptr(QList<QTableWidgetItem *> *self) {
  delete self;
}

//  the QMetaType of QList<QTableWidgetItem *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTableWidgetItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QTableWidgetItem *>>());
}

//  the QMetaSequence of QList<QTableWidgetItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTableWidgetItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTableWidgetItem *>>());
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
