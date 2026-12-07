//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextoption.h>
#include <QtCore/QList>
#include <QtGui/QTextOption>

//  QTextOption::QTextOption()
extern "C" Q_DECL_EXPORT
QTextOption *ritual_ZN11QTextOptionC1Ev() {
  return new QTextOption();
}

//  QTextOption::QTextOption(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
QTextOption *ritual_ZN11QTextOptionC1E6QFlagsIN2Qt13AlignmentFlagEE(
    int alignment) {
  return new QTextOption(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  QTextOption::~QTextOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOptionD1Ev(QTextOption *self) {
  delete self;
}

//  QTextOption::QTextOption(const QTextOption &o)
extern "C" Q_DECL_EXPORT
QTextOption *ritual_ZN11QTextOptionC1ERKS_(const QTextOption *o) {
  return new QTextOption(*o);
}

//  QTextOption &QTextOption::operator=(const QTextOption &o)
extern "C" Q_DECL_EXPORT
QTextOption *ritual_ZN11QTextOptionaSERKS_(
    QTextOption *self,
    const QTextOption *o) {
  return &(self->operator=(*o));
}

//  void QTextOption::setAlignment(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption12setAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QTextOption *self,
    int alignment) {
  self->setAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  Qt::Alignment QTextOption::alignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QTextOption9alignmentEv(const QTextOption *self) {
  return static_cast<int>(self->alignment().toInt());
}

//  void QTextOption::setTextDirection(Qt::LayoutDirection aDirection)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption16setTextDirectionEN2Qt15LayoutDirectionE(
    QTextOption *self,
    Qt::LayoutDirection aDirection) {
  self->setTextDirection(aDirection);
}

//  Qt::LayoutDirection QTextOption::textDirection() const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK11QTextOption13textDirectionEv(
    const QTextOption *self) {
  return self->textDirection();
}

//  void QTextOption::setWrapMode(WrapMode wrap)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption11setWrapModeENS_8WrapModeE(
    QTextOption *self,
    QTextOption::WrapMode wrap) {
  self->setWrapMode(wrap);
}

//  WrapMode QTextOption::wrapMode() const
extern "C" Q_DECL_EXPORT
QTextOption::WrapMode ritual_ZNK11QTextOption8wrapModeEv(
    const QTextOption *self) {
  return self->wrapMode();
}

//  void QTextOption::setFlags(Flags flags)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption8setFlagsE6QFlagsINS_4FlagEE(
    QTextOption *self,
    int flags) {
  self->setFlags(QFlags<QTextOption::Flag>::fromInt(flags));
}

//  Flags QTextOption::flags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QTextOption5flagsEv(const QTextOption *self) {
  return static_cast<int>(self->flags().toInt());
}

//  void QTextOption::setTabStopDistance(qreal tabStopDistance)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption18setTabStopDistanceEd(
    QTextOption *self,
    qreal tabStopDistance) {
  self->setTabStopDistance(tabStopDistance);
}

//  qreal QTextOption::tabStopDistance() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QTextOption15tabStopDistanceEv(const QTextOption *self) {
  return self->tabStopDistance();
}

//  void QTextOption::setTabArray(const QList<qreal> &tabStops)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption11setTabArrayERK5QListIdE(
    QTextOption *self,
    const QList<qreal> *tabStops) {
  self->setTabArray(*tabStops);
}

//  QList<qreal> QTextOption::tabArray() const
extern "C" Q_DECL_EXPORT
QList<qreal> *ritual_ZNK11QTextOption8tabArrayEv(const QTextOption *self) {
  return new QList<qreal>(self->tabArray());
}

//  void QTextOption::setTabs(const QList<Tab> &tabStops)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption7setTabsERK5QListINS_3TabEE(
    QTextOption *self,
    const QList<QTextOption::Tab> *tabStops) {
  self->setTabs(*tabStops);
}

//  QList<Tab> QTextOption::tabs() const
extern "C" Q_DECL_EXPORT
QList<QTextOption::Tab> *ritual_ZNK11QTextOption4tabsEv(
    const QTextOption *self) {
  return new QList<QTextOption::Tab>(self->tabs());
}

//  void QTextOption::setUseDesignMetrics(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption19setUseDesignMetricsEb(
    QTextOption *self,
    bool b) {
  self->setUseDesignMetrics(b);
}

//  bool QTextOption::useDesignMetrics() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTextOption16useDesignMetricsEv(const QTextOption *self) {
  return self->useDesignMetrics();
}

//  a QList<qreal> a ritual of QTextOption gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextOption__QList_qreal(QList<qreal> *self) {
  delete self;
}

//  a QList<QTextOption::Tab> a ritual of QTextOption gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QTextOption__QList_QTextOption_Tab(
    QList<QTextOption::Tab> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint QTextOption::align
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption5align(QTextOption *self) {
  return self->align;
}

//  writes the data member uint QTextOption::align
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption5align(QTextOption *self, uint value) {
  self->align = value;
}

//  reads the data member uint QTextOption::wordWrap
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption8wordWrap(QTextOption *self) {
  return self->wordWrap;
}

//  writes the data member uint QTextOption::wordWrap
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption8wordWrap(QTextOption *self, uint value) {
  self->wordWrap = value;
}

//  reads the data member uint QTextOption::design
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption6design(QTextOption *self) {
  return self->design;
}

//  writes the data member uint QTextOption::design
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption6design(QTextOption *self, uint value) {
  self->design = value;
}

//  reads the data member uint QTextOption::direction
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption9direction(QTextOption *self) {
  return self->direction;
}

//  writes the data member uint QTextOption::direction
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption9direction(QTextOption *self, uint value) {
  self->direction = value;
}

//  reads the data member uint QTextOption::unused
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption6unused(QTextOption *self) {
  return self->unused;
}

//  writes the data member uint QTextOption::unused
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption6unused(QTextOption *self, uint value) {
  self->unused = value;
}

//  reads the data member uint QTextOption::f
extern "C" Q_DECL_EXPORT
uint ritual_get_11QTextOption1f(QTextOption *self) {
  return self->f;
}

//  writes the data member uint QTextOption::f
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption1f(QTextOption *self, uint value) {
  self->f = value;
}

//  reads the data member qreal QTextOption::tab
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextOption3tab(QTextOption *self) {
  return self->tab;
}

//  writes the data member qreal QTextOption::tab
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption3tab(QTextOption *self, qreal value) {
  self->tab = value;
}

//  reads the data member QTextOptionPrivate * QTextOption::d
extern "C" Q_DECL_EXPORT
QTextOptionPrivate *ritual_get_11QTextOption1d(QTextOption *self) {
  return self->d;
}

//  writes the data member QTextOptionPrivate * QTextOption::d
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption1d(
    QTextOption *self,
    QTextOptionPrivate *value) {
  self->d = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextOption, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextOption() {
  return new QMetaType(QMetaType::fromType<QTextOption>());
}
