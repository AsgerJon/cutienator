//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickpath_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>

//  const QMetaObject *QQuickPathText::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK14QQuickPathText10metaObjectEv(
    const QQuickPathText *self) {
  return self->metaObject();
}

//  void *QQuickPathText::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN14QQuickPathText11qt_metacastEPKc(
    QQuickPathText *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickPathText::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN14QQuickPathText11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickPathText *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickPathText::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN14QQuickPathText2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickPathText::tr(s, c, n));
}

//  QQuickPathText::QQuickPathText(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickPathText *ritual_ZN14QQuickPathTextC1EP7QObject(QObject *parent) {
  return new QQuickPathText(parent);
}

//  void QQuickPathText::addToPath(QPainterPath &path)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText9addToPathER12QPainterPath(
    QQuickPathText *self,
    QPainterPath *path) {
  self->addToPath(*path);
}

//  qreal QQuickPathText::x() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathText1xEv(const QQuickPathText *self) {
  return self->x();
}

//  qreal QQuickPathText::y() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathText1yEv(const QQuickPathText *self) {
  return self->y();
}

//  QString QQuickPathText::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQuickPathText4textEv(const QQuickPathText *self) {
  return new QString(self->text());
}

//  QFont QQuickPathText::font() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK14QQuickPathText4fontEv(const QQuickPathText *self) {
  return new QFont(self->font());
}

//  void QQuickPathText::setX(qreal x)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText4setXEd(QQuickPathText *self, qreal x) {
  self->setX(x);
}

//  void QQuickPathText::setY(qreal y)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText4setYEd(QQuickPathText *self, qreal y) {
  self->setY(y);
}

//  void QQuickPathText::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText7setTextERK7QString(
    QQuickPathText *self,
    const QString *text) {
  self->setText(*text);
}

//  void QQuickPathText::setFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText7setFontERK5QFont(
    QQuickPathText *self,
    const QFont *font) {
  self->setFont(*font);
}

//  qreal QQuickPathText::width() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathText5widthEv(const QQuickPathText *self) {
  return self->width();
}

//  qreal QQuickPathText::height() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QQuickPathText6heightEv(const QQuickPathText *self) {
  return self->height();
}

//  void QQuickPathText::xChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText8xChangedEv(QQuickPathText *self) {
  self->xChanged();
}

//  void QQuickPathText::yChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText8yChangedEv(QQuickPathText *self) {
  self->yChanged();
}

//  void QQuickPathText::textChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText11textChangedEv(QQuickPathText *self) {
  self->textChanged();
}

//  void QQuickPathText::fontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText11fontChangedEv(QQuickPathText *self) {
  self->fontChanged();
}

//  void QQuickPathText::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQuickPathText10invalidateEv(QQuickPathText *self) {
  self->invalidate();
}

//  void QQuickPathText::updatePath() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK14QQuickPathText10updatePathEv(const QQuickPathText *self) {
  self->updatePath();
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)
#include <QtGui/qpainterpath.h>
#include <QtCore/qlist.h>

//  reads the data member QString QQuickPathText::_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQuickPathText5_text(QQuickPathText *self) {
  return new QString(self->_text);
}

//  writes the data member QString QQuickPathText::_text
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathText5_text(
    QQuickPathText *self,
    const QString *value) {
  self->_text = *value;
}

//  reads the data member qreal QQuickPathText::_x
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickPathText2_x(QQuickPathText *self) {
  return self->_x;
}

//  writes the data member qreal QQuickPathText::_x
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathText2_x(QQuickPathText *self, qreal value) {
  self->_x = value;
}

//  reads the data member qreal QQuickPathText::_y
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QQuickPathText2_y(QQuickPathText *self) {
  return self->_y;
}

//  writes the data member qreal QQuickPathText::_y
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathText2_y(QQuickPathText *self, qreal value) {
  self->_y = value;
}

//  reads the data member QFont QQuickPathText::_font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_14QQuickPathText5_font(QQuickPathText *self) {
  return &self->_font;
}

//  writes the data member QFont QQuickPathText::_font
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathText5_font(
    QQuickPathText *self,
    const QFont *value) {
  self->_font = *value;
}

//  reads the data member QPainterPath QQuickPathText::_path
extern "C" Q_DECL_EXPORT
QPainterPath *ritual_get_14QQuickPathText5_path(QQuickPathText *self) {
  return &self->_path;
}

//  writes the data member QPainterPath QQuickPathText::_path
extern "C" Q_DECL_EXPORT
void ritual_set_14QQuickPathText5_path(
    QQuickPathText *self,
    const QPainterPath *value) {
  self->_path = *value;
}

//  QList<QQuickPathText *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickPathText *> *ritual_list_make_QQuickPathText_ptr() {
  return new QList<QQuickPathText *>();
}

//  void QList<QQuickPathText *>::append(const QQuickPathText * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickPathText_ptr(
    QList<QQuickPathText *> *self,
    QQuickPathText *element) {
  self->append(element);
}

//  qsizetype QList<QQuickPathText *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickPathText_ptr(
    const QList<QQuickPathText *> *self) {
  return self->size();
}

//  const QQuickPathText * &QList<QQuickPathText *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QQuickPathText *ritual_list_at_QQuickPathText_ptr(
    const QList<QQuickPathText *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickPathText *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickPathText_ptr(QList<QQuickPathText *> *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_path)
#if QT_CONFIG(quick_path)

//  the QMetaType of QList<QQuickPathText *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickPathText_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickPathText *>>());
}

//  the QMetaSequence of QList<QQuickPathText *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickPathText_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickPathText *>>());
}

#endif  // QT_CONFIG(quick_path)
#endif  // QT_CONFIG(quick_path)
