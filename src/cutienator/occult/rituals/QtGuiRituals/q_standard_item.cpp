//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qstandarditemmodel.h, Qt 6.12.0. Changes made here are lost, save
//  'ritual_cute_item_fits_not', written by hand on 2026-12-24, and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#include <QtGui/qstandarditemmodel.h>
#include <QtCore/qstring.h>
#include <QtGui/qicon.h>
#include <QtCore/qvariant.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qsize.h>
#include <QtGui/qfont.h>
#include <QtGui/qbrush.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>

//  A QStandardItem that Python can take functions over in. Every QStandardItem
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(standarditemmodel)
typedef const QVariant * (*CuteQStandardItemCall0)(const void *, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void (*CuteQStandardItemCall1)(const void *, const QModelRoleDataSpan *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void (*CuteQStandardItemCall2)(const void *, const QVariant *, int, int *);
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
typedef void * (*CuteQStandardItemCall3)(const void *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
typedef int (*CuteQStandardItemCall4)(const void *, int *);
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQStandardItemCall5)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
typedef void (*CuteQStandardItemCall6)(const void *, QDataStream *, int *);
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)
//  By hand on 2026-12-23 (the ledger's P225): sorting asks the program.
typedef bool (*CuteQStandardItemCallLess)(const void *, const void *, int *);
//  By hand on 2026-12-23 (the ledger's P223); see cute_ends.cpp.
void cuteEndOfQtGui(const void *object);
//  By hand on 2026-12-23 (the ledger's P227); see cute_item_order.cpp.
#include <functional>
#include <typeinfo>
bool cuteOrderKept();
void cuteOrderForget();
void cuteOrderEnter();
void cuteOrderLeave();
bool cuteOrderOf(
    const void *mine, const void *other, const std::function<bool()> &ask);
class CuteQStandardItem : public QStandardItem {
public:
  using QStandardItem::QStandardItem;
  CuteQStandardItem(const QStandardItem & other) : QStandardItem(other) {}
  void *taken[8] = {};
  //  By hand on 2026-12-23 (the ledger's P223): Qt tells of its end.
  ~CuteQStandardItem() override { cuteEndOfQtGui(this); }

  bool take(const char *key, void *call) {
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK13QStandardItem4dataEi")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK13QStandardItem9multiDataE18QModelRoleDataSpan")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZN13QStandardItem7setDataERK8QVarianti")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK13QStandardItem5cloneEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK13QStandardItem4typeEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZN13QStandardItem4readER11QDataStream")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)
#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
    if (!std::strcmp(key, "_ZNK13QStandardItem5writeER11QDataStream")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)
    if (!std::strcmp(key, "_ZNK13QStandardItemltERKS_")) {
      taken[7] = call;
      return true;
    }
    return false;
  }

  //  bool QStandardItem::operator<(const QStandardItem &other) const, by
  //  hand on 2026-12-23 (the ledger's P225): the '__lt__' of the program.
  bool operator<(const QStandardItem &other) const override {
    //  The same question gets the same answer while a sort runs, where Python
    //  is asked, for the order or for the data. By hand on 2026-12-23 (the
    //  ledger's P227).
    if (!taken[7] && !taken[0] && !cuteOrderKept() && !(
            typeid(other) == typeid(CuteQStandardItem) &&
            static_cast<const CuteQStandardItem &>(other).taken[0]))
      return QStandardItem::operator<(other);
    return cuteOrderOf(this, &other, [&] { return cuteLess(other); });
  }

  //  What the program answers, or Qt.
  bool cuteLess(const QStandardItem &other) const {
    if (taken[7]) {
      int cuteHandled = 0;
      auto cuteCall = reinterpret_cast<CuteQStandardItemCallLess>(taken[7]);
      const bool cuteGiven = cuteCall(this, &other, &cuteHandled);
      if (cuteHandled)
        return cuteGiven;
    }
    return QStandardItem::operator<(other);
  }

#if QT_CONFIG(standarditemmodel)
  //  QVariant QStandardItem::data(int role) const
  QVariant data(int role) const override {
    if (taken[0]) {
      //  Qt's own 'operator<' of another item may ask this, in the middle of
      //  a sort. By hand on 2026-12-23 (the ledger's P227).
      cuteOrderEnter();
      int cuteHandled = 0;
      CuteQStandardItemCall0 cuteCall = reinterpret_cast<CuteQStandardItemCall0>(taken[0]);
      const QVariant * cuteGiven = cuteCall(this, role, &cuteHandled);
      cuteOrderLeave();
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QStandardItem::data(role);
  }
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
  //  void QStandardItem::multiData(QModelRoleDataSpan roleDataSpan) const
  void multiData(QModelRoleDataSpan roleDataSpan) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQStandardItemCall1 cuteCall = reinterpret_cast<CuteQStandardItemCall1>(taken[1]);
      cuteCall(this, &roleDataSpan, &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItem::multiData(roleDataSpan);
  }
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
  //  void QStandardItem::setData(const QVariant &value, int role)
  void setData(const QVariant &value, int role) override {
    //  By hand on 2026-12-23 (the ledger's P227): another order from here on.
    cuteOrderForget();
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQStandardItemCall2 cuteCall = reinterpret_cast<CuteQStandardItemCall2>(taken[2]);
      cuteCall(this, &value, role, &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItem::setData(value, role);
  }
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
  //  QStandardItem *QStandardItem::clone() const
  QStandardItem *clone() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQStandardItemCall3 cuteCall = reinterpret_cast<CuteQStandardItemCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QStandardItem *>(cuteGiven);
    }
    //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
    return new CuteQStandardItem(*this);
  }
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
  //  int QStandardItem::type() const
  int type() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQStandardItemCall4 cuteCall = reinterpret_cast<CuteQStandardItemCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QStandardItem::type();
  }
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
  //  void QStandardItem::read(QDataStream &in)
  void read(QDataStream &in) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQStandardItemCall5 cuteCall = reinterpret_cast<CuteQStandardItemCall5>(taken[5]);
      cuteCall(this, &in, &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItem::read(in);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)

#if QT_CONFIG(standarditemmodel)
#if !defined(QT_NO_DATASTREAM)
  //  void QStandardItem::write(QDataStream &out) const
  void write(QDataStream &out) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQStandardItemCall6 cuteCall = reinterpret_cast<CuteQStandardItemCall6>(taken[6]);
      cuteCall(this, &out, &cuteHandled);
      if (cuteHandled) return;
    }
    QStandardItem::write(out);
  }
#endif  // !defined(QT_NO_DATASTREAM)
#endif  // QT_CONFIG(standarditemmodel)
};

//  Whether an item is of the class above, and so tells of its end. By hand on
//  2026-12-23 (the ledger's P223), for cute_ends.cpp.
bool cuteTellsEnd(const QStandardItem *item) {
  return dynamic_cast<const CuteQStandardItem *>(item);
}

//  QStandardItem::QStandardItem()
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemC1Ev() {
  return new CuteQStandardItem();
}

//  QStandardItem::QStandardItem(const QString &text)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemC1ERK7QString(const QString *text) {
  return new CuteQStandardItem(*text);
}

//  QStandardItem::QStandardItem(const QIcon &icon, const QString &text)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemC1ERK5QIconRK7QString(
    const QIcon *icon,
    const QString *text) {
  return new CuteQStandardItem(*icon, *text);
}

//  QStandardItem::QStandardItem(int rows, int columns)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemC1Eii(int rows, int columns) {
  return new CuteQStandardItem(rows, columns);
}

//  QStandardItem::~QStandardItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItemD1Ev(QStandardItem *self) {
  delete self;
}

//  QVariant QStandardItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QStandardItem4dataEi(
    const QStandardItem *self,
    int role) {
  return new QVariant(self->data(role));
}

//  void QStandardItem::multiData(QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QStandardItem9multiDataE18QModelRoleDataSpan(
    const QStandardItem *self,
    const QModelRoleDataSpan *roleDataSpan) {
  self->multiData(*roleDataSpan);
}

//  void QStandardItem::setData(const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem7setDataERK8QVarianti(
    QStandardItem *self,
    const QVariant *value,
    int role) {
  self->setData(*value, role);
}

//  void QStandardItem::clearData()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9clearDataEv(QStandardItem *self) {
  self->clearData();
}

//  QString QStandardItem::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem4textEv(const QStandardItem *self) {
  return new QString(self->text());
}

//  void QStandardItem::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem7setTextERK7QString(
    QStandardItem *self,
    const QString *text) {
  self->setText(*text);
}

//  QIcon QStandardItem::icon() const
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZNK13QStandardItem4iconEv(const QStandardItem *self) {
  return new QIcon(self->icon());
}

//  void QStandardItem::setIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem7setIconERK5QIcon(
    QStandardItem *self,
    const QIcon *icon) {
  self->setIcon(*icon);
}

//  QString QStandardItem::toolTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem7toolTipEv(const QStandardItem *self) {
  return new QString(self->toolTip());
}

//  void QStandardItem::setToolTip(const QString &toolTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10setToolTipERK7QString(
    QStandardItem *self,
    const QString *toolTip) {
  self->setToolTip(*toolTip);
}

#if !defined(QT_NO_STATUSTIP)
//  QString QStandardItem::statusTip() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem9statusTipEv(const QStandardItem *self) {
  return new QString(self->statusTip());
}
#endif  // !defined(QT_NO_STATUSTIP)

#if !defined(QT_NO_STATUSTIP)
//  void QStandardItem::setStatusTip(const QString &statusTip)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12setStatusTipERK7QString(
    QStandardItem *self,
    const QString *statusTip) {
  self->setStatusTip(*statusTip);
}
#endif  // !defined(QT_NO_STATUSTIP)

#if QT_CONFIG(whatsthis)
//  QString QStandardItem::whatsThis() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem9whatsThisEv(const QStandardItem *self) {
  return new QString(self->whatsThis());
}
#endif  // QT_CONFIG(whatsthis)

#if QT_CONFIG(whatsthis)
//  void QStandardItem::setWhatsThis(const QString &whatsThis)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12setWhatsThisERK7QString(
    QStandardItem *self,
    const QString *whatsThis) {
  self->setWhatsThis(*whatsThis);
}
#endif  // QT_CONFIG(whatsthis)

//  QSize QStandardItem::sizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK13QStandardItem8sizeHintEv(const QStandardItem *self) {
  return new QSize(self->sizeHint());
}

//  void QStandardItem::setSizeHint(const QSize &sizeHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem11setSizeHintERK5QSize(
    QStandardItem *self,
    const QSize *sizeHint) {
  self->setSizeHint(*sizeHint);
}

//  QFont QStandardItem::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK13QStandardItem4fontEv(const QStandardItem *self) {
  return new QFont(self->font());
}

//  void QStandardItem::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem7setFontERK5QFont(
    QStandardItem *self,
    const QFont *font) {
  self->setFont(*font);
}

//  Qt::Alignment QStandardItem::textAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem13textAlignmentEv(const QStandardItem *self) {
  return static_cast<int>(self->textAlignment().toInt());
}

//  void QStandardItem::setTextAlignment(Qt::Alignment textAlignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem16setTextAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QStandardItem *self,
    int textAlignment) {
  self->setTextAlignment(QFlags<Qt::AlignmentFlag>::fromInt(textAlignment));
}

//  QBrush QStandardItem::background() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK13QStandardItem10backgroundEv(const QStandardItem *self) {
  return new QBrush(self->background());
}

//  void QStandardItem::setBackground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13setBackgroundERK6QBrush(
    QStandardItem *self,
    const QBrush *brush) {
  self->setBackground(*brush);
}

//  QBrush QStandardItem::foreground() const
extern "C" Q_DECL_EXPORT
QBrush *ritual_ZNK13QStandardItem10foregroundEv(const QStandardItem *self) {
  return new QBrush(self->foreground());
}

//  void QStandardItem::setForeground(const QBrush &brush)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13setForegroundERK6QBrush(
    QStandardItem *self,
    const QBrush *brush) {
  self->setForeground(*brush);
}

//  Qt::CheckState QStandardItem::checkState() const
extern "C" Q_DECL_EXPORT
Qt::CheckState ritual_ZNK13QStandardItem10checkStateEv(
    const QStandardItem *self) {
  return self->checkState();
}

//  void QStandardItem::setCheckState(Qt::CheckState checkState)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13setCheckStateEN2Qt10CheckStateE(
    QStandardItem *self,
    Qt::CheckState checkState) {
  self->setCheckState(checkState);
}

//  QString QStandardItem::accessibleText() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem14accessibleTextEv(
    const QStandardItem *self) {
  return new QString(self->accessibleText());
}

//  void QStandardItem::setAccessibleText(const QString &accessibleText)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem17setAccessibleTextERK7QString(
    QStandardItem *self,
    const QString *accessibleText) {
  self->setAccessibleText(*accessibleText);
}

//  QString QStandardItem::accessibleDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QStandardItem21accessibleDescriptionEv(
    const QStandardItem *self) {
  return new QString(self->accessibleDescription());
}

//  void QStandardItem::setAccessibleDescription(const QString
//      &accessibleDescription)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem24setAccessibleDescriptionERK7QString(
    QStandardItem *self,
    const QString *accessibleDescription) {
  self->setAccessibleDescription(*accessibleDescription);
}

//  Qt::ItemFlags QStandardItem::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem5flagsEv(const QStandardItem *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QStandardItem::setFlags(Qt::ItemFlags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem8setFlagsE6QFlagsIN2Qt8ItemFlagEE(
    QStandardItem *self,
    int flags) {
  self->setFlags(QFlags<Qt::ItemFlag>::fromInt(flags));
}

//  bool QStandardItem::isEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem9isEnabledEv(const QStandardItem *self) {
  return self->isEnabled();
}

//  void QStandardItem::setEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10setEnabledEb(
    QStandardItem *self,
    bool enabled) {
  self->setEnabled(enabled);
}

//  bool QStandardItem::isEditable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem10isEditableEv(const QStandardItem *self) {
  return self->isEditable();
}

//  void QStandardItem::setEditable(bool editable)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem11setEditableEb(
    QStandardItem *self,
    bool editable) {
  self->setEditable(editable);
}

//  bool QStandardItem::isSelectable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem12isSelectableEv(const QStandardItem *self) {
  return self->isSelectable();
}

//  void QStandardItem::setSelectable(bool selectable)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13setSelectableEb(
    QStandardItem *self,
    bool selectable) {
  self->setSelectable(selectable);
}

//  bool QStandardItem::isCheckable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem11isCheckableEv(const QStandardItem *self) {
  return self->isCheckable();
}

//  void QStandardItem::setCheckable(bool checkable)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12setCheckableEb(
    QStandardItem *self,
    bool checkable) {
  self->setCheckable(checkable);
}

//  bool QStandardItem::isAutoTristate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem14isAutoTristateEv(const QStandardItem *self) {
  return self->isAutoTristate();
}

//  void QStandardItem::setAutoTristate(bool tristate)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem15setAutoTristateEb(
    QStandardItem *self,
    bool tristate) {
  self->setAutoTristate(tristate);
}

//  bool QStandardItem::isUserTristate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem14isUserTristateEv(const QStandardItem *self) {
  return self->isUserTristate();
}

//  void QStandardItem::setUserTristate(bool tristate)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem15setUserTristateEb(
    QStandardItem *self,
    bool tristate) {
  self->setUserTristate(tristate);
}

#if QT_CONFIG(draganddrop)
//  bool QStandardItem::isDragEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem13isDragEnabledEv(const QStandardItem *self) {
  return self->isDragEnabled();
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QStandardItem::setDragEnabled(bool dragEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem14setDragEnabledEb(
    QStandardItem *self,
    bool dragEnabled) {
  self->setDragEnabled(dragEnabled);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  bool QStandardItem::isDropEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem13isDropEnabledEv(const QStandardItem *self) {
  return self->isDropEnabled();
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QStandardItem::setDropEnabled(bool dropEnabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem14setDropEnabledEb(
    QStandardItem *self,
    bool dropEnabled) {
  self->setDropEnabled(dropEnabled);
}
#endif  // QT_CONFIG(draganddrop)

//  QStandardItem *QStandardItem::parent() const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK13QStandardItem6parentEv(
    const QStandardItem *self) {
  return self->parent();
}

//  int QStandardItem::row() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem3rowEv(const QStandardItem *self) {
  return self->row();
}

//  int QStandardItem::column() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem6columnEv(const QStandardItem *self) {
  return self->column();
}

//  QModelIndex QStandardItem::index() const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK13QStandardItem5indexEv(const QStandardItem *self) {
  return new QModelIndex(self->index());
}

//  QStandardItemModel *QStandardItem::model() const
extern "C" Q_DECL_EXPORT
QStandardItemModel *ritual_ZNK13QStandardItem5modelEv(
    const QStandardItem *self) {
  return self->model();
}

//  int QStandardItem::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem8rowCountEv(const QStandardItem *self) {
  return self->rowCount();
}

//  void QStandardItem::setRowCount(int rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem11setRowCountEi(QStandardItem *self, int rows) {
  self->setRowCount(rows);
}

//  int QStandardItem::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem11columnCountEv(const QStandardItem *self) {
  return self->columnCount();
}

//  void QStandardItem::setColumnCount(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem14setColumnCountEi(
    QStandardItem *self,
    int columns) {
  self->setColumnCount(columns);
}

//  bool QStandardItem::hasChildren() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItem11hasChildrenEv(const QStandardItem *self) {
  return self->hasChildren();
}

//  QStandardItem *QStandardItem::child(int row, int column) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK13QStandardItem5childEii(
    const QStandardItem *self,
    int row,
    int column) {
  return self->child(row, column);
}

//  void QStandardItem::setChild(int row, int column, QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem8setChildEiiPS_(
    QStandardItem *self,
    int row,
    int column,
    QStandardItem *item) {
  self->setChild(row, column, item);
}

//  void QStandardItem::setChild(int row, QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem8setChildEiPS_(
    QStandardItem *self,
    int row,
    QStandardItem *item) {
  self->setChild(row, item);
}

//  void QStandardItem::insertRow(int row, const QList<QStandardItem *>
//      &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9insertRowEiRK5QListIPS_E(
    QStandardItem *self,
    int row,
    const QList<QStandardItem *> *items) {
  self->insertRow(row, *items);
}

//  void QStandardItem::insertColumn(int column, const QList<QStandardItem *>
//      &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12insertColumnEiRK5QListIPS_E(
    QStandardItem *self,
    int column,
    const QList<QStandardItem *> *items) {
  self->insertColumn(column, *items);
}

//  void QStandardItem::insertRows(int row, const QList<QStandardItem *>
//      &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10insertRowsEiRK5QListIPS_E(
    QStandardItem *self,
    int row,
    const QList<QStandardItem *> *items) {
  self->insertRows(row, *items);
}

//  void QStandardItem::insertRows(int row, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10insertRowsEii(
    QStandardItem *self,
    int row,
    int count) {
  self->insertRows(row, count);
}

//  void QStandardItem::insertColumns(int column, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13insertColumnsEii(
    QStandardItem *self,
    int column,
    int count) {
  self->insertColumns(column, count);
}

//  void QStandardItem::removeRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9removeRowEi(QStandardItem *self, int row) {
  self->removeRow(row);
}

//  void QStandardItem::removeColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12removeColumnEi(
    QStandardItem *self,
    int column) {
  self->removeColumn(column);
}

//  void QStandardItem::removeRows(int row, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10removeRowsEii(
    QStandardItem *self,
    int row,
    int count) {
  self->removeRows(row, count);
}

//  void QStandardItem::removeColumns(int column, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem13removeColumnsEii(
    QStandardItem *self,
    int column,
    int count) {
  self->removeColumns(column, count);
}

//  void QStandardItem::appendRow(const QList<QStandardItem *> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9appendRowERK5QListIPS_E(
    QStandardItem *self,
    const QList<QStandardItem *> *items) {
  self->appendRow(*items);
}

//  void QStandardItem::appendRows(const QList<QStandardItem *> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem10appendRowsERK5QListIPS_E(
    QStandardItem *self,
    const QList<QStandardItem *> *items) {
  self->appendRows(*items);
}

//  void QStandardItem::appendColumn(const QList<QStandardItem *> &items)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12appendColumnERK5QListIPS_E(
    QStandardItem *self,
    const QList<QStandardItem *> *items) {
  self->appendColumn(*items);
}

//  void QStandardItem::insertRow(int row, QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9insertRowEiPS_(
    QStandardItem *self,
    int row,
    QStandardItem *item) {
  self->insertRow(row, item);
}

//  void QStandardItem::appendRow(QStandardItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem9appendRowEPS_(
    QStandardItem *self,
    QStandardItem *item) {
  self->appendRow(item);
}

//  QStandardItem *QStandardItem::takeChild(int row, int column)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItem9takeChildEii(
    QStandardItem *self,
    int row,
    int column) {
  return self->takeChild(row, column);
}

//  QList<QStandardItem *> QStandardItem::takeRow(int row)
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_ZN13QStandardItem7takeRowEi(
    QStandardItem *self,
    int row) {
  return new QList<QStandardItem *>(self->takeRow(row));
}

//  QList<QStandardItem *> QStandardItem::takeColumn(int column)
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_ZN13QStandardItem10takeColumnEi(
    QStandardItem *self,
    int column) {
  return new QList<QStandardItem *>(self->takeColumn(column));
}

//  void QStandardItem::sortChildren(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem12sortChildrenEiN2Qt9SortOrderE(
    QStandardItem *self,
    int column,
    Qt::SortOrder order) {
  self->sortChildren(column, order);
}

//  QStandardItem *QStandardItem::clone() const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZNK13QStandardItem5cloneEv(const QStandardItem *self) {
  return self->clone();
}

//  int QStandardItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QStandardItem4typeEv(const QStandardItem *self) {
  return self->type();
}

#if !defined(QT_NO_DATASTREAM)
//  void QStandardItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem4readER11QDataStream(
    QStandardItem *self,
    QDataStream *in) {
  self->read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QStandardItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK13QStandardItem5writeER11QDataStream(
    const QStandardItem *self,
    QDataStream *out) {
  self->write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  bool QStandardItem::operator<(const QStandardItem &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QStandardItemltERKS_(
    const QStandardItem *self,
    const QStandardItem *other) {
  return self->operator<(*other);
}

//  The same, of just the class of Qt, by hand on 2026-12-23 (the ledger's
//  P225): what 'super().__lt__(other)' runs.
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK13QStandardItemltERKS_(
    const QStandardItem *self, const QStandardItem *other) {
  return self->QStandardItem::operator<(*other);
}

//  QStandardItem::QStandardItem(const QStandardItem &other)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemC1ERKS_(const QStandardItem *other) {
  return new CuteQStandardItem(*other);
}

//  QStandardItem &QStandardItem::operator=(const QStandardItem &other)
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_ZN13QStandardItemaSERKS_(
    QStandardItem *self,
    const QStandardItem *other) {
  return &(self->operator=(*other));
}

//  void QStandardItem::emitDataChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QStandardItem15emitDataChangedEv(QStandardItem *self) {
  self->emitDataChanged();
}

//  a Python function taken by a CuteQStandardItem, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStandardItem(
    QStandardItem *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStandardItem *>(self)->take(key, call);
}

//  the QMetaType of QStandardItem, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStandardItem() {
  return new QMetaType(QMetaType::fromType<QStandardItem>());
}

//  QVariant QStandardItem::data(int role) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK13QStandardItem4dataEi(
    const QStandardItem *self,
    int role) {
  return new QVariant(self->QStandardItem::data(role));
}

//  void QStandardItem::multiData(QModelRoleDataSpan roleDataSpan) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QStandardItem9multiDataE18QModelRoleDataSpan(
    const QStandardItem *self,
    const QModelRoleDataSpan *roleDataSpan) {
  self->QStandardItem::multiData(*roleDataSpan);
}

//  void QStandardItem::setData(const QVariant &value, int role)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QStandardItem7setDataERK8QVarianti(
    QStandardItem *self,
    const QVariant *value,
    int role) {
  self->QStandardItem::setData(*value, role);
}

//  QStandardItem *QStandardItem::clone() const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_own_ZNK13QStandardItem5cloneEv(
    const QStandardItem *self) {
  //  By hand on 2026-12-23 (the ledger's P223): one that tells of its end.
  return new CuteQStandardItem(*self);
}

//  int QStandardItem::type() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK13QStandardItem4typeEv(const QStandardItem *self) {
  return self->QStandardItem::type();
}

#if !defined(QT_NO_DATASTREAM)
//  void QStandardItem::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN13QStandardItem4readER11QDataStream(
    QStandardItem *self,
    QDataStream *in) {
  self->QStandardItem::read(*in);
}
#endif  // !defined(QT_NO_DATASTREAM)

#if !defined(QT_NO_DATASTREAM)
//  void QStandardItem::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK13QStandardItem5writeER11QDataStream(
    const QStandardItem *self,
    QDataStream *out) {
  self->QStandardItem::write(*out);
}
#endif  // !defined(QT_NO_DATASTREAM)

//  QList<QStandardItem *>::QList()
extern "C" Q_DECL_EXPORT
QList<QStandardItem *> *ritual_list_make_QStandardItem_ptr() {
  return new QList<QStandardItem *>();
}

//  void QList<QStandardItem *>::append(const QStandardItem * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QStandardItem_ptr(
    QList<QStandardItem *> *self,
    QStandardItem *element) {
  self->append(element);
}

//  qsizetype QList<QStandardItem *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QStandardItem_ptr(
    const QList<QStandardItem *> *self) {
  return self->size();
}

//  By hand on 2026-12-24 (the ledger's P274): why an item is not to be put
//  into another, or into a model, where 'place' is null: 1 for the
//  'invisibleRootItem' of a model, which is in no item and which its model
//  removes; 2 where it is the place itself or has it inside. 0 otherwise.
extern "C" Q_DECL_EXPORT
int ritual_cute_item_fits_not(
    const QStandardItem *item, const QStandardItem *place) {
  if (item->model() && item->model()->invisibleRootItem() == item)
    return 1;
  for (; place; place = place->parent())
    if (place == item)
      return 2;
  return 0;
}

//  const QStandardItem * &QList<QStandardItem *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QStandardItem *ritual_list_at_QStandardItem_ptr(
    const QList<QStandardItem *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QStandardItem *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QStandardItem_ptr(QList<QStandardItem *> *self) {
  delete self;
}

//  the QMetaType of QList<QStandardItem *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QStandardItem_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QStandardItem *>>());
}

//  the QMetaSequence of QList<QStandardItem *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QStandardItem_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QStandardItem *>>());
}

#endif  // QT_CONFIG(standarditemmodel)
#endif  // QT_CONFIG(standarditemmodel)
