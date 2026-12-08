//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextoption.h>
#include <QtCore/qchar.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

//  QTextOption::Tab::Tab()
extern "C" Q_DECL_EXPORT
QTextOption::Tab *ritual_ZN11QTextOption3TabC1Ev() {
  return new QTextOption::Tab();
}

//  QTextOption::Tab::Tab(qreal pos, TabType tabType, QChar delim)
extern "C" Q_DECL_EXPORT
QTextOption::Tab *ritual_ZN11QTextOption3TabC1EdNS_7TabTypeE5QChar(
    qreal pos,
    QTextOption::TabType tabType,
    const QChar *delim) {
  return new QTextOption::Tab(pos, tabType, *delim);
}

//  bool QTextOption::Tab::operator==(const Tab &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTextOption3TabeqERKS0_(
    const QTextOption::Tab *self,
    const QTextOption::Tab *other) {
  return self->operator==(*other);
}

//  bool QTextOption::Tab::operator!=(const Tab &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTextOption3TabneERKS0_(
    const QTextOption::Tab *self,
    const QTextOption::Tab *other) {
  return self->operator!=(*other);
}

//  QTextOption::Tab::Tab(const QTextOption::Tab &other)
extern "C" Q_DECL_EXPORT
QTextOption::Tab *ritual_ZN11QTextOption3TabC1ERKS0_(
    const QTextOption::Tab *other) {
  return new QTextOption::Tab(*other);
}

//  QTextOption::Tab::~Tab()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextOption3TabD1Ev(QTextOption::Tab *self) {
  delete self;
}

//  reads the data member qreal QTextOption::Tab::position
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextOption3Tab8position(QTextOption::Tab *self) {
  return self->position;
}

//  writes the data member qreal QTextOption::Tab::position
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption3Tab8position(
    QTextOption::Tab *self,
    qreal value) {
  self->position = value;
}

//  reads the data member TabType QTextOption::Tab::type
extern "C" Q_DECL_EXPORT
QTextOption::TabType ritual_get_11QTextOption3Tab4type(
    QTextOption::Tab *self) {
  return self->type;
}

//  writes the data member TabType QTextOption::Tab::type
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption3Tab4type(
    QTextOption::Tab *self,
    QTextOption::TabType value) {
  self->type = value;
}

//  reads the data member QChar QTextOption::Tab::delimiter
extern "C" Q_DECL_EXPORT
QChar *ritual_get_11QTextOption3Tab9delimiter(QTextOption::Tab *self) {
  return &self->delimiter;
}

//  writes the data member QChar QTextOption::Tab::delimiter
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextOption3Tab9delimiter(
    QTextOption::Tab *self,
    const QChar *value) {
  self->delimiter = *value;
}

//  the QMetaType of QTextOption::Tab, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextOption_Tab() {
  return new QMetaType(QMetaType::fromType<QTextOption::Tab>());
}

//  QList<QTextOption::Tab>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextOption::Tab> *ritual_list_make_QTextOption__Tab() {
  return new QList<QTextOption::Tab>();
}

//  void QList<QTextOption::Tab>::append(const QTextOption::Tab &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextOption__Tab(
    QList<QTextOption::Tab> *self,
    const QTextOption::Tab *element) {
  self->append(*element);
}

//  qsizetype QList<QTextOption::Tab>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextOption__Tab(
    const QList<QTextOption::Tab> *self) {
  return self->size();
}

//  const QTextOption::Tab &QList<QTextOption::Tab>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextOption::Tab *ritual_list_at_QTextOption__Tab(
    const QList<QTextOption::Tab> *self,
    long long index) {
  return new QTextOption::Tab(self->at(index));
}

//  QList<QTextOption::Tab>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextOption__Tab(QList<QTextOption::Tab> *self) {
  delete self;
}

//  the QMetaType of QList<QTextOption::Tab>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextOption__Tab() {
  return new QMetaType(QMetaType::fromType<QList<QTextOption::Tab>>());
}

//  the QMetaSequence of QList<QTextOption::Tab>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextOption__Tab() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextOption::Tab>>());
}
