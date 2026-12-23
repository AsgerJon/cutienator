//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qlistwidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/qlistwidget.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtGui/qfont.h>
#include <QtGui/qbrush.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QListWidgetItem that Python can take functions over in. Every QListWidgetItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(listwidget)
typedef void * (*CuteQListWidgetItemCall0)(const void *, int *);
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
typedef const QVariant * (*CuteQListWidgetItemCall1)(const void *, int, int *);
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
typedef void (*CuteQListWidgetItemCall2)(const void *, int, const QVariant *, int *);
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQListWidgetItemCall3)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQListWidgetItemCall4)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)
//  By hand on 2026-12-23 (the ledger's P225): sorting asks the program.
typedef bool (*CuteQListWidgetItemCallLess)(const void *, const void *, int *);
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
class CuteQListWidgetItem : public QListWidgetItem {
public:
  using QListWidgetItem::QListWidgetItem;
  CuteQListWidgetItem(const QListWidgetItem & other) : QListWidgetItem(other) {}
  void *taken[6] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQListWidgetItem() override { cuteEndOfQtWidgets(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK15QListWidgetItem5cloneEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK15QListWidgetItem4dataEi")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN15QListWidgetItem7setDataEiRK8QVariant")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZN15QListWidgetItem4readER11QDataStream")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZNK15QListWidgetItem5writeER11QDataStream")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK15QListWidgetItemltERKS_")) {
      taken[5] = call;
      return true;
    }
    return false;
  }

  //  bool QListWidgetItem::operator<(const QListWidgetItem &other) const, by
  //  hand on 2026-12-23 (the ledger's P225): the '__lt__' of the program.
  bool operator<(const QListWidgetItem &other) const override {
    //  The same question gets the same answer while a sort runs, where Python
    //  is asked, for the order or for the data. By hand on 2026-12-23 (the
    //  ledger's P227).
    if (!taken[5] && !taken[1] && !cuteOrderKept() && !(
            typeid(other) == typeid(CuteQListWidgetItem) &&
            static_cast<const CuteQListWidgetItem &>(other).taken[1]))
      return QListWidgetItem::operator<(other);
    return cuteOrderOf(this, &other, [&] { return cuteLess(other); });
  }

  //  What the program answers, or Qt.
  bool cuteLess(const QListWidgetItem &other) const {
    if (taken[5]) {
      int cuteHandled = 0;
      auto cuteCall = reinterpret_cast<CuteQListWidgetItemCallLess>(taken[5]);
      const bool cuteGiven = cuteCall(this, &other, &cuteHandled);
      if (cuteHandled)
        return cuteGiven;
    }
    return QListWidgetItem::operator<(other);
  }

#if QT_CONFIG(listwidget)
  //  QListWidgetItem *QListWidgetItem::clone() const
  QListWidgetItem *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQListWidgetItemCall0 call = reinterpret_cast<CuteQListWidgetItemCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QListWidgetItem *>(given);
    }
    //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
    return new CuteQListWidgetItem(*this);
  }
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
  //  QVariant QListWidgetItem::data(int role) const
  QVariant data(int role) const override {
    if (taken[1]) {
      //  Qt's own 'operator<' of another item may ask this, in the middle of
      //  a sort. By hand on 2026-12-23 (the ledger's P227).
      cuteOrderEnter();
      int handled = 0;
      CuteQListWidgetItemCall1 call = reinterpret_cast<CuteQListWidgetItemCall1>(taken[1]);
      const QVariant * given = call(this, role, &handled);
      cuteOrderLeave();
      if (handled && given) return *given;
    }
    return QListWidgetItem::data(role);
  }
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
  //  void QListWidgetItem::setData(int role, const QVariant &value)
  void setData(int role, const QVariant &value) override {
    //  By hand on 2026-12-23 (the ledger's P227): another order from here on.
    cuteOrderForget();
    if (taken[2]) {
      int handled = 0;
      CuteQListWidgetItemCall2 call = reinterpret_cast<CuteQListWidgetItemCall2>(taken[2]);
      call(this, role, &value, &handled);
      if (handled) return;
    }
    QListWidgetItem::setData(role, value);
  }
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
  //  void QListWidgetItem::read(QDataStream &in)
  void read(QDataStream &in) override {
    if (taken[3]) {
      int handled = 0;
      CuteQListWidgetItemCall3 call = reinterpret_cast<CuteQListWidgetItemCall3>(taken[3]);
      call(this, &in, &handled);
      if (handled) return;
    }
    QListWidgetItem::read(in);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
#if !defined(QT_NO_DATASTREAM)
  //  void QListWidgetItem::write(QDataStream &out) const
  void write(QDataStream &out) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQListWidgetItemCall4 call = reinterpret_cast<CuteQListWidgetItemCall4>(taken[4]);
      call(this, &out, &handled);
      if (handled) return;
    }
    QListWidgetItem::write(out);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(listwidget)
};

//  Whether an item is of the class above, and so tells of its end. By hand on
//  2026-12-23 (the ledger's P223), for cute_ends.cpp.
bool cuteTellsEnd(const QListWidgetItem *item) {
  return dynamic_cast<const CuteQListWidgetItem *>(item);
}

//  QListWidgetItem::QListWidgetItem(QListWidget *listview, int type)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN15QListWidgetItemC1EP11QListWidgeti(
    QListWidget *listview,
    int type) {
  return new CuteQListWidgetItem(listview, type);
}

//  QListWidgetItem::QListWidgetItem(const QString &text, QListWidget
//      *listview, int type)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN15QListWidgetItemC1ERK7QStringP11QListWidgeti(
    const QString *text,
    QListWidget *listview,
    int type) {
  return new CuteQListWidgetItem(*text, listview, type);
}

//  QListWidgetItem::QListWidgetItem(const QIcon &icon, const QString &text,
//      QListWidget *listview, int type)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN15QListWidgetItemC1ERK5QIconRK7QStringP11QListWidgeti(
    const QIcon *icon,
    const QString *text,
    QListWidget *listview,
    int type) {
  return new CuteQListWidgetItem(*icon, *text, listview, type);
}

//  QListWidgetItem::QListWidgetItem(const QListWidgetItem &other)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN15QListWidgetItemC1ERKS_(
    const QListWidgetItem *other) {
  return new CuteQListWidgetItem(*other);
}

//  QListWidgetItem::~QListWidgetItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItemD1Ev(QListWidgetItem *self) {
  delete self;
}

//  QListWidgetItem *QListWidgetItem::clone() const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK15QListWidgetItem5cloneEv(
    const QListWidgetItem *self) {
  return self->clone();
}

//  QListWidget *QListWidgetItem::listWidget() const
extern "C" Q_DECL_EXPORT
QListWidget *ritual_ZNK15QListWidgetItem10listWidgetEv(
    const QListWidgetItem *self) {
  return self->listWidget();
}

//  void QListWidgetItem::setSelected(bool select)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem11setSelectedEb(
    QListWidgetItem *self,
    bool select) {
  self->setSelected(select);
}

//  bool QListWidgetItem::isSelected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QListWidgetItem10isSelectedEv(const QListWidgetItem *self) {
  return self->isSelected();
}

//  void QListWidgetItem::setHidden(bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem9setHiddenEb(
    QListWidgetItem *self,
    bool hide) {
  self->setHidden(hide);
}

//  bool QListWidgetItem::isHidden() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QListWidgetItem8isHiddenEv(const QListWidgetItem *self) {
  return self->isHidden();
}

//  Qt::ItemFlags QListWidgetItem::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QListWidgetItem5flagsEv(const QListWidgetItem *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QListWidgetItem::setFlags(Qt::ItemFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem8setFlagsE6QFlagsIN2Qt8ItemFlagEE(
    QListWidgetItem *self,
    int flags) {
  self->setFlags(QFlags<Qt::ItemFlag>::fromInt(flags));
}

//  QString QListWidgetItem::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QListWidgetItem4textEv(const QListWidgetItem *self) {
  return new QString(self->text());
}

//  void QListWidgetItem::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem7setTextERK7QString(
    QListWidgetItem *self,
    const QString *text) {
  self->setText(*text);
}

//  QIcon QListWidgetItem::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK15QListWidgetItem4iconEv(const QListWidgetItem *self) {
  return new QIcon(self->icon());
}

//  void QListWidgetItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem7setIconERK5QIcon(
    QListWidgetItem *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  QString QListWidgetItem::statusTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QListWidgetItem9statusTipEv(
    const QListWidgetItem *self) {
  return new QString(self->statusTip());
}

//  void QListWidgetItem::setStatusTip(const QString &statusTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem12setStatusTipERK7QString(
    QListWidgetItem *self,
    const QString *statusTip) {
  self->setStatusTip(*statusTip);
}

#if QT_CONFIG(tooltip)
//  QString QListWidgetItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QListWidgetItem7toolTipEv(const QListWidgetItem *self) {
  return new QString(self->toolTip());
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(tooltip)
//  void QListWidgetItem::setToolTip(const QString &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem10setToolTipERK7QString(
    QListWidgetItem *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}
#endif  // QT_CONFIG(tooltip)

#if QT_CONFIG(whatsthis)
//  QString QListWidgetItem::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QListWidgetItem9whatsThisEv(
    const QListWidgetItem *self) {
  return new QString(self->whatsThis());
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(whatsthis)
//  void QListWidgetItem::setWhatsThis(const QString &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem12setWhatsThisERK7QString(
    QListWidgetItem *self,
    const QString *whatsThis) {
  self->setWhatsThis(*whatsThis);
}
#endif  // QT_CONFIG(whatsthis)

//  QFont QListWidgetItem::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK15QListWidgetItem4fontEv(const QListWidgetItem *self) {
  return new QFont(self->font());
}

//  void QListWidgetItem::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem7setFontERK5QFont(
    QListWidgetItem *self,
    const QFont *font) {
  self->setFont(*font);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  int QListWidgetItem::textAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QListWidgetItem13textAlignmentEv(
    const QListWidgetItem *self) {
  return self->textAlignment();
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_DEPRECATED_SINCE(6, 4)
//  void QListWidgetItem::setTextAlignment(int alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem16setTextAlignmentEi(
    QListWidgetItem *self,
    int alignment) {
  self->setTextAlignment(alignment);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

#if QT_DEPRECATED_SINCE(6, 4)
//  void QListWidgetItem::setTextAlignment(Qt::AlignmentFlag alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem16setTextAlignmentEN2Qt13AlignmentFlagE(
    QListWidgetItem *self,
    Qt::AlignmentFlag alignment) {
  self->setTextAlignment(alignment);
}
#endif  // QT_DEPRECATED_SINCE(6, 4)

//  void QListWidgetItem::setTextAlignment(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem16setTextAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QListWidgetItem *self,
    int alignment) {
  self->setTextAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  QBrush QListWidgetItem::background() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK15QListWidgetItem10backgroundEv(
    const QListWidgetItem *self) {
  return new QBrush(self->background());
}

//  void QListWidgetItem::setBackground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem13setBackgroundERK6QBrush(
    QListWidgetItem *self,
    const QBrush *brush) {
  self->setBackground(*brush);
}

//  QBrush QListWidgetItem::foreground() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK15QListWidgetItem10foregroundEv(
    const QListWidgetItem *self) {
  return new QBrush(self->foreground());
}

//  void QListWidgetItem::setForeground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem13setForegroundERK6QBrush(
    QListWidgetItem *self,
    const QBrush *brush) {
  self->setForeground(*brush);
}

//  Qt::CheckState QListWidgetItem::checkState() const
extern "C" Q_DECL_EXPORT
Qt::CheckState ritual_ZNK15QListWidgetItem10checkStateEv(
    const QListWidgetItem *self) {
  return self->checkState();
}

//  void QListWidgetItem::setCheckState(Qt::CheckState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem13setCheckStateEN2Qt10CheckStateE(
    QListWidgetItem *self,
    Qt::CheckState state) {
  self->setCheckState(state);
}

//  QSize QListWidgetItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK15QListWidgetItem8sizeHintEv(const QListWidgetItem *self) {
  return new QSize(self->sizeHint());
}

//  void QListWidgetItem::setSizeHint(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem11setSizeHintERK5QSize(
    QListWidgetItem *self,
    const QSize *size) {
  self->setSizeHint(*size);
}

//  QVariant QListWidgetItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK15QListWidgetItem4dataEi(
    const QListWidgetItem *self,
    int role) {
  return new QVariant(self->data(role));
}

//  void QListWidgetItem::setData(int role, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem7setDataEiRK8QVariant(
    QListWidgetItem *self,
    int role,
    const QVariant *value) {
  self->setData(role, *value);
}

//  bool QListWidgetItem::operator<(const QListWidgetItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QListWidgetItemltERKS_(
    const QListWidgetItem *self,
    const QListWidgetItem *other) {
  return self->operator<(*other);
}

//  The same, of just the class of Qt, by hand on 2026-12-23 (the ledger's
//  P225): what 'super().__lt__(other)' runs.
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QListWidgetItemltERKS_(
    const QListWidgetItem *self, const QListWidgetItem *other) {
  return self->QListWidgetItem::operator<(*other);
}

#if !defined(QT_NO_DATASTREAM)
//  void QListWidgetItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QListWidgetItem4readER11QDataStream(
    QListWidgetItem *self,
    QDataStream *in) {
  self->read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QListWidgetItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15QListWidgetItem5writeER11QDataStream(
    const QListWidgetItem *self,
    QDataStream *out) {
  self->write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QListWidgetItem &QListWidgetItem::operator=(const QListWidgetItem &other)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN15QListWidgetItemaSERKS_(
    QListWidgetItem *self,
    const QListWidgetItem *other) {
  return &(self->operator=(*other));
}

//  int QListWidgetItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15QListWidgetItem4typeEv(const QListWidgetItem *self) {
  return self->type();
}


//  a Python function taken by a CuteQListWidgetItem, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QListWidgetItem(
    QListWidgetItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQListWidgetItem *>(self)->take(key, call);
}

//  QListWidgetItem *QListWidgetItem::clone() const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_own_ZNK15QListWidgetItem5cloneEv(
    const QListWidgetItem *self) {
  //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
  return new CuteQListWidgetItem(*self);
}

//  QVariant QListWidgetItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK15QListWidgetItem4dataEi(
    const QListWidgetItem *self,
    int role) {
  return new QVariant(self->QListWidgetItem::data(role));
}

//  void QListWidgetItem::setData(int role, const QVariant &value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QListWidgetItem7setDataEiRK8QVariant(
    QListWidgetItem *self,
    int role,
    const QVariant *value) {
  self->QListWidgetItem::setData(role, *value);
}

//  QList<QListWidgetItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *> *ritual_list_make_QListWidgetItem_ptr() {
  return new QList<QListWidgetItem *>();
}

//  void QList<QListWidgetItem *>::append(const QListWidgetItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QListWidgetItem_ptr(
    QList<QListWidgetItem *> *self,
    QListWidgetItem *element) {
  self->append(element);
}

//  qsizetype QList<QListWidgetItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QListWidgetItem_ptr(
    const QList<QListWidgetItem *> *self) {
  return self->size();
}

//  const QListWidgetItem * &QList<QListWidgetItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_list_at_QListWidgetItem_ptr(
    const QList<QListWidgetItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QListWidgetItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QListWidgetItem_ptr(QList<QListWidgetItem *> *self) {
  delete self;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)









#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by hand on 2026-11-30: the rituals of QHash<QString,
//  QListWidgetItem *>, which the cute class calls; written as the generator
//  writes those of other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QListWidgetItem *>: QHash<QString, QListWidgetItem *>()
extern "C" Q_DECL_EXPORT
QHash<QString, QListWidgetItem *> *ritual_map_make_QHash_QString_QListWidgetItem_ptr() {
  return new QHash<QString, QListWidgetItem *>();
}

//  QHash<QString, QListWidgetItem *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QListWidgetItem_ptr(
    QHash<QString, QListWidgetItem *> *self,
    const QString *key,
    QListWidgetItem *value) {
  self->insert(*key, value);
}

//  QHash<QString, QListWidgetItem *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QListWidgetItem_ptr(
    const QHash<QString, QListWidgetItem *> *self) {
  return self->size();
}

//  QHash<QString, QListWidgetItem *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QListWidgetItem_ptr(
    const QHash<QString, QListWidgetItem *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QListWidgetItem *>: the value at a place
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_map_value_QHash_QString_QListWidgetItem_ptr(
    const QHash<QString, QListWidgetItem *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, QListWidgetItem *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QListWidgetItem_ptr(
    const QHash<QString, QListWidgetItem *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QListWidgetItem *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_map_get_QHash_QString_QListWidgetItem_ptr(
    const QHash<QString, QListWidgetItem *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, QListWidgetItem *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QListWidgetItem_ptr(QHash<QString, QListWidgetItem *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

#if !defined(QT_NO_DATASTREAM)
//  void QListWidgetItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QListWidgetItem4readER11QDataStream(
    QListWidgetItem *self,
    QDataStream *in) {
  self->QListWidgetItem::read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QListWidgetItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK15QListWidgetItem5writeER11QDataStream(
    const QListWidgetItem *self,
    QDataStream *out) {
  self->QListWidgetItem::write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  QHash<QListWidgetItem *, QString>: QHash<QListWidgetItem *, QString>()
extern "C" Q_DECL_EXPORT
QHash<QListWidgetItem *, QString> *ritual_map_make_QHash_QListWidgetItem_ptr_QString() {
  return new QHash<QListWidgetItem *, QString>();
}

//  QHash<QListWidgetItem *, QString>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QListWidgetItem_ptr_QString(
    QHash<QListWidgetItem *, QString> *self,
    QListWidgetItem *key,
    const QString *value) {
  self->insert(key, *value);
}

//  QHash<QListWidgetItem *, QString>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QListWidgetItem_ptr_QString(
    const QHash<QListWidgetItem *, QString> *self) {
  return self->size();
}

//  QHash<QListWidgetItem *, QString>: the key at a place
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_map_key_QHash_QListWidgetItem_ptr_QString(
    const QHash<QListWidgetItem *, QString> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QListWidgetItem *, QString>: the value at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_value_QHash_QListWidgetItem_ptr_QString(
    const QHash<QListWidgetItem *, QString> *self,
    long long index) {
  return new QString(*std::next(self->constBegin(), index));
}

//  QHash<QListWidgetItem *, QString>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QListWidgetItem_ptr_QString(
    const QHash<QListWidgetItem *, QString> *self,
    QListWidgetItem *key) {
  return self->contains(key);
}

//  QHash<QListWidgetItem *, QString>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QString *ritual_map_get_QHash_QListWidgetItem_ptr_QString(
    const QHash<QListWidgetItem *, QString> *self,
    QListWidgetItem *key) {
  return new QString(self->value(key));
}

//  QHash<QListWidgetItem *, QString>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QListWidgetItem_ptr_QString(
    QHash<QListWidgetItem *, QString> *self) {
  delete self;
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  the QMetaType of QListWidgetItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QListWidgetItem() {
  return new QMetaType(QMetaType::fromType<QListWidgetItem>());
}

//  the QMetaType of QList<QListWidgetItem *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QListWidgetItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QListWidgetItem *>>());
}

//  the QMetaSequence of QList<QListWidgetItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QListWidgetItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QListWidgetItem *>>());
}

//  the QMetaType of QHash<QString, QListWidgetItem *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QListWidgetItem_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QListWidgetItem *>>());
}

//  the QMetaAssociation of QHash<QString, QListWidgetItem *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QListWidgetItem_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QListWidgetItem *>>());
}

//  the QMetaType of QHash<QListWidgetItem *, QString>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QListWidgetItem_ptr_QString() {
  return new QMetaType(QMetaType::fromType<QHash<QListWidgetItem *, QString>>());
}

//  the QMetaAssociation of QHash<QListWidgetItem *, QString>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QListWidgetItem_ptr_QString() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QListWidgetItem *, QString>>());
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)
