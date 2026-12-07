//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qstringtokenizer.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qstringtokenizer.h>

//  QStringTokenizerBaseBase::~QStringTokenizerBaseBase()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QStringTokenizerBaseBaseD1Ev(
    QStringTokenizerBaseBase *self) {
  delete self;
}

//  QStringTokenizerBaseBase::QStringTokenizerBaseBase(Qt::SplitBehavior sb,
//      Qt::CaseSensitivity cs)
extern "C" Q_DECL_EXPORT
QStringTokenizerBaseBase *ritual_ZN24QStringTokenizerBaseBaseC1E6QFlagsIN2Qt18SplitBehaviorFlagsEENS1_15CaseSensitivityE(
    int sb,
    Qt::CaseSensitivity cs) {
  return new QStringTokenizerBaseBase(
      QFlags<Qt::SplitBehaviorFlags>::fromInt(sb),
      cs);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt::SplitBehavior QStringTokenizerBaseBase::m_sb
extern "C" Q_DECL_EXPORT
int ritual_get_24QStringTokenizerBaseBase4m_sb(
    QStringTokenizerBaseBase *self) {
  return static_cast<int>(self->m_sb.toInt());
}

//  writes the data member Qt::SplitBehavior QStringTokenizerBaseBase::m_sb
extern "C" Q_DECL_EXPORT
void ritual_set_24QStringTokenizerBaseBase4m_sb(
    QStringTokenizerBaseBase *self,
    int value) {
  self->m_sb = QFlags<Qt::SplitBehaviorFlags>::fromInt(value);
}

//  reads the data member Qt::CaseSensitivity QStringTokenizerBaseBase::m_cs
extern "C" Q_DECL_EXPORT
Qt::CaseSensitivity ritual_get_24QStringTokenizerBaseBase4m_cs(
    QStringTokenizerBaseBase *self) {
  return self->m_cs;
}

//  writes the data member Qt::CaseSensitivity QStringTokenizerBaseBase::m_cs
extern "C" Q_DECL_EXPORT
void ritual_set_24QStringTokenizerBaseBase4m_cs(
    QStringTokenizerBaseBase *self,
    Qt::CaseSensitivity value) {
  self->m_cs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStringTokenizerBaseBase, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStringTokenizerBaseBase() {
  return new QMetaType(QMetaType::fromType<QStringTokenizerBaseBase>());
}
